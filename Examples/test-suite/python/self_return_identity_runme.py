from self_return_identity import Counter, DerivedCounter, DirCounter
from swig_test_utils import swig_assert, swig_check

checks = 0


def ok(cond, msg):
    global checks
    swig_assert(cond, msg)
    checks += 1


def eq(lhs, rhs):
    global checks
    swig_check(lhs, rhs)
    checks += 1


base_live = Counter.live()

# Methods returning *this give back the original wrapper
a = Counter(10)
ok(a.Inc() is a, "Inc() is not the original wrapper")
ok(a.Inc(5) is a, "overloaded Inc(int) is not the original wrapper")
ok(a.IncPtr() is a, "IncPtr() is not the original wrapper")
ok(a.Self() is a, "const Self() is not the original wrapper")
eq(a.get_n(), 17)

# Ownership is preserved by rebinding
a = a.Inc()
ok(a.thisown, "rebound wrapper lost ownership")
eq(Counter.live(), base_live + 1)
eq(a.get_n(), 18)
a = a.Inc().Inc(2).IncPtr()
eq(a.get_n(), 22)
eq(Counter.live(), base_live + 1)
del a
eq(Counter.live(), base_live)

# Derived class keeps its wrapper and type
d = DerivedCounter(3)
ok(d.Inc() is d, "DerivedCounter.Inc() is not the original wrapper")
d = d.Inc()
eq(d.twice(), 10)
eq(Counter.live(), base_live + 1)
del d
eq(Counter.live(), base_live)

# Methods returning another object still give a distinct, non-owning wrapper
b = Counter(1)
c = Counter(2)
x = b.Other(c)
ok(x is not b, "Other(c) returned self")
eq(x.get_n(), 2)
ok(not x.thisown, "Other(c) wrapper must not own")
y = b.OtherPtr(c)
ok(y is not b, "OtherPtr(c) returned self")
eq(y.get_n(), 2)
ok(b.OtherPtr(None) is None, "OtherPtr(None) is not None")
ok(b.Other(b) is b, "Other(b) is not the original wrapper")

# A new object returned by a member function is a new owning wrapper
n = b.Clone()
ok(n is not b, "Clone() returned self")
ok(n.thisown, "Clone() wrapper must own")
eq(n.get_n(), 1)
eq(Counter.live(), base_live + 3)
del n
eq(Counter.live(), base_live + 2)

# Static member function has no self
g = Counter.Global()
eq(g.get_n(), 100)

# Director class, plain instance and Python subclass
p = DirCounter(4)
ok(p.Inc() is p, "DirCounter.Inc() is not the original wrapper")
p = p.Inc()
eq(p.get(), 6)


class PyCounter(DirCounter):
    def get(self):
        return 1000 + DirCounter.get(self)


q = PyCounter(1)
ok(q.Inc() is q, "PyCounter.Inc() is not the original wrapper")
q = q.Inc()
eq(q.get(), 1003)

print("self_return_identity: {} checks passed".format(checks))
