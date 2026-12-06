# Grader pilot overlay (not upstream): identical checks for base and PR head.
import sys

from director_stale_error_2671 import *
from swig_test_utils import swig_assert, swig_check


class GoodHandler(Handler):
    def handle(self, value):
        return value + 1


class BadHandler(Handler):
    def handle(self, value):
        raise ValueError("boom %d" % value)


# Keep the handlers alive: Invoker stores a raw pointer.
good_handler = GoodHandler()
bad_handler = BadHandler()
good = Invoker(good_handler)
bad = Invoker(bad_handler)


def no_error_set():
    # A stale indicator surfaces on the next Python-level operation or as SystemError.
    swig_check(good.call_propagate(10), 11)


def case_good_propagate():
    swig_check(good.call_propagate(10), 11)


def case_good_catch_director():
    swig_check(good.call_catch_director(10), 11)


def case_catch_director_continue():
    swig_check(bad.call_catch_director(42), -1)
    no_error_set()


def case_catch_director_repeat():
    swig_check(bad.call_catch_director(1), -1)
    swig_check(bad.call_catch_director(2), -1)
    no_error_set()


def case_catch_all_continue():
    swig_check(bad.call_catch_all(42), -2)
    no_error_set()


def case_catch_pyerr_clear_continue():
    swig_check(bad.call_catch_pyerr_clear(42), -3)
    no_error_set()


def case_propagate_original_error():
    try:
        bad.call_propagate(7)
    except ValueError as e:
        swig_check(str(e), "boom 7")
    else:
        swig_assert(False, "ValueError was not raised")
    no_error_set()


CASES = [
    case_good_propagate,
    case_good_catch_director,
    case_catch_director_continue,
    case_catch_director_repeat,
    case_catch_all_continue,
    case_catch_pyerr_clear_continue,
    case_propagate_original_error,
]

if len(sys.argv) == 3 and sys.argv[1] == "--case":
    # Child process: run one case so a crash cannot hide the other results.
    dict((c.__name__, c) for c in CASES)[sys.argv[2]]()
    sys.exit(0)

import subprocess

failed = []
for case in CASES:
    proc = subprocess.run([sys.executable, __file__, "--case", case.__name__],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
    if proc.returncode == 0:
        print("PASS %s" % case.__name__)
    else:
        failed.append(case.__name__)
        lines = proc.stdout.strip().splitlines()
        print("FAIL %s: exit %d: %s" % (case.__name__, proc.returncode, lines[-1] if lines else ""))

print("director_stale_error_2671: %d cases, %d passed, %d failed" % (len(CASES), len(CASES) - len(failed), len(failed)))
if failed:
    sys.exit(1)
