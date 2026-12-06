import test_shadow
from swig_test_utils import swig_assert, swig_check
import contextlib
import inspect
import io


def call_capture(func, *args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = func(*args)
    return r, buf.getvalue()


r = test_shadow.global_func(3, 4)
swig_assert(r == 7)

r = test_shadow.shadowed_func(5, 6)
swig_assert(r == 30)

r = test_shadow.plain_func(10, 3)
swig_assert(r == 7)

# inspect.getsource does not work with -builtin
if not test_shadow.is_python_builtin():
    src = inspect.getsource(test_shadow.global_func)
    swig_assert("SHADOW WORKS" in src)
    src = inspect.getsource(test_shadow.shadowed_func)
    swig_assert("SHADOW WORKS" in src)
    src = inspect.getsource(test_shadow.plain_func)
    swig_assert("SHADOW WORKS" not in src)

    # Runtime: the shadow body must execute on each call
    r, out = call_capture(test_shadow.global_func, 3, 4)
    swig_check(r, 7)
    swig_check(out, "SHADOW WORKS\n")
    r, out = call_capture(test_shadow.shadowed_func, 5, 6)
    swig_check(r, 30)
    swig_check(out, "SHADOW WORKS\n")
    r, out = call_capture(test_shadow.plain_func, 10, 3)
    swig_check(r, 7)
    swig_check(out, "")
    # Shadowed functions are Python functions, not the raw C wrapper
    swig_assert(inspect.isfunction(test_shadow.global_func))
    swig_assert(inspect.isfunction(test_shadow.shadowed_func))
