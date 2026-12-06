import python_typemap_member_qualified as m
from swig_test_utils import swig_check

a = m.A()
b = m.B()
c = m.C()

# Qualified in typemap applies to the targeted member setter only
a.v = 42
swig_check(a.v, 1011)

# Unrelated struct with the same member name uses the unqualified typemap
b.v = 42
swig_check(b.v, 22)

# Members without a named typemap use the default setter and getter
a.w = 5
swig_check(a.w, 5)
b.w = 6
swig_check(b.w, 6)

# Qualified in typemap inside a namespace
c.v = 42
swig_check(c.v, 33)

# Function parameters named v use the unqualified typemap, not A::v
swig_check(a.get_param(42), 22)
swig_check(m.free_param(42), 22)
