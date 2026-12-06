"""Independent behaviour probe for SWIG PR #3452 (Python kwargs with overloads).

Usage: python3 overload_kwargs_probe.py <dir containing built overload_kwargs modules>
Runs every case on its own and prints PASS/FAIL per case, so baseline and
candidate are judged by the same assertions. Exit status = number of failures.
"""
import sys
import threading

sys.path.insert(0, sys.argv[1])

results = []


def case(name, fn):
    try:
        fn()
        results.append((name, "PASS", ""))
    except Exception as e:  # noqa: BLE001
        results.append((name, "FAIL", "%s: %s" % (type(e).__name__, e)))


def eq(a, b):
    if a != b:
        raise AssertionError("%r != %r" % (a, b))


def raises_type_error(fn, must_contain=None):
    try:
        fn()
    except TypeError as e:
        if must_contain is not None and must_contain not in str(e):
            raise AssertionError("TypeError message %r lacks %r" % (str(e), must_contain))
        return
    raise AssertionError("no TypeError raised")


import overload_kwargs as m  # noqa: E402

S = m.MyStruct


def s():
    return S(5.0, 6.0)


# Constructors
case("ctor positional ()", lambda: eq((S().getA(), S().getB()), (0.0, 0.0)))
case("ctor positional (5,6)", lambda: eq((s().getA(), s().getB()), (5.0, 6.0)))
case("ctor keyword (a=3,b=4)", lambda: eq((S(a=3.0, b=4.0).getA(), S(a=3.0, b=4.0).getB()), (3.0, 4.0)))
case("ctor mixed (5,b=6)", lambda: eq((S(5.0, b=6.0).getA(), S(5.0, b=6.0).getB()), (5.0, 6.0)))
case("ctor unknown kw rejects", lambda: raises_type_error(lambda: S(nonexistent=10)))
case("ctor duplicate pos+kw rejects", lambda: raises_type_error(lambda: S(1.0, a=2.0)))

# Methods
case("method positional foo()", lambda: eq(s().foo(), 0.0))
case("method positional foo(1,2)", lambda: eq(s().foo(1.0, 2.0), 3.0))
case("method keyword foo(x,y)", lambda: eq(s().foo(x=10.0, y=20.0), 30.0))
case("method mixed foo(1,y=2)", lambda: eq(s().foo(1.0, y=2.0), 3.0))
case("method mixed baz(1,y=2)", lambda: eq(s().baz(1, y=2), 3))
case("method kw name selects bar(aa=)", lambda: eq(s().bar(aa=3), 3))
case("method kw name selects bar(bb=)", lambda: eq(s().bar(bb="hi"), "hi"))
case("method kw subset baz(x=5)", lambda: eq(s().baz(x=5), 5))
case("method kw subset baz(x=1,y=2)", lambda: eq(s().baz(x=1, y=2), 3))
case("method same kw diff type dup(v=3)", lambda: eq(s().dup(v=3), 3))
case("method same kw diff type dup(v='seven')", lambda: eq(s().dup(v="seven"), "seven"))
case("method typed(value=21)", lambda: eq(s().typed(value=21), 42))
case("method typed(value='hello')", lambda: eq(s().typed(value="hello"), 5))
case("method defaults midDefault(x=1)", lambda: eq(s().midDefault(x=1), 301))
case("method defaults midDefault(x=1,z=2)", lambda: eq(s().midDefault(x=1, z=2), 103))
case("method unknown kw rejects", lambda: raises_type_error(lambda: s().foo(nonexistent=1.0)))
case("method wrong kw type rejects", lambda: raises_type_error(lambda: s().foo(x="a", y=2.0)))
case("method duplicate pos+kw rejects", lambda: raises_type_error(lambda: s().baz(1, x=2)))
case("method too many positional rejects", lambda: raises_type_error(lambda: s().baz(1, 2, 3)))
case("method wrong positional type rejects", lambda: raises_type_error(lambda: s().foo("a", "b")))

# Static and global
case("static keyword sfoo(x=3)", lambda: eq(S.sfoo(x=3.0), 6.0))
case("static keyword sfoo(x=3,y=4)", lambda: eq(S.sfoo(x=3.0, y=4.0), 12.0))
case("static positional sfoo(3,4)", lambda: eq(S.sfoo(3.0, 4.0), 12.0))
case("global positional gfoo()", lambda: eq(m.gfoo(), 0.0))
case("global positional gfoo(1,2)", lambda: eq(m.gfoo(1.0, 2.0), 3.0))
case("global keyword gfoo(x,y)", lambda: eq(m.gfoo(x=1.0, y=2.0), 3.0))
case("global mixed gfoo(1,y=2)", lambda: eq(m.gfoo(1.0, y=2.0), 3.0))
case("global unknown kw rejects", lambda: raises_type_error(lambda: m.gfoo(nonexistent=1.0)))

# Matched overload raising TypeError must propagate, not try another overload
case("risky positional ok", lambda: eq(s().risky(5), 5))
case("risky keyword ok risky(v=5)", lambda: eq(s().risky(v=5), 5))
case("risky(v=-5) propagates own TypeError", lambda: raises_type_error(lambda: s().risky(v=-5), "negative value"))
case("risky(-5) positional propagates own TypeError", lambda: raises_type_error(lambda: s().risky(-5), "negative value"))


def threaded():
    errs = []
    obj = s()

    def worker():
        try:
            for _ in range(200):
                eq(obj.foo(x=1.0, y=2.0), 3.0)
                raises_type_error(lambda: obj.risky(v=-5), "negative value")
                raises_type_error(lambda: obj.foo(nonexistent=1.0))
        except Exception as e:  # noqa: BLE001
            errs.append(e)

    ts = [threading.Thread(target=worker) for _ in range(4)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    if errs:
        raise errs[0]


case("threaded kwargs dispatch (4x200)", threaded)

# -builtin fallback module
import overload_kwargs_builtin as b  # noqa: E402

case("builtin positional bfoo(3)", lambda: eq(b.bfoo(3), 3))
case("builtin positional bfoo(1,2)", lambda: eq(b.bfoo(1, 2), 3))
case("builtin keyword bfoo(x=3) rejects (positional-only)", lambda: raises_type_error(lambda: b.bfoo(x=3)))

fails = 0
for name, status, detail in results:
    print("%-4s %s%s" % (status, name, ("  [" + detail + "]") if detail else ""))
    if status != "PASS":
        fails += 1
print("TOTAL %d PASS %d FAIL %d" % (len(results), len(results) - fails, fails))
sys.exit(fails)
