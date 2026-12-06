from cpp11_shared_ptr_container_dispatch import StringVector, IntVector, SmartWidget, PlainWidget
from swig_test_utils import swig_check

# Issue 952 reproduction: item assignment on a %shared_ptr std::vector
v = StringVector()
v.append("foo")
v[0] = "bar"
swig_check(v[0], "bar")
swig_check(len(v), 1)

v = StringVector(2)
v[1] = "abc"
swig_check(v[0], "")
swig_check(v[1], "abc")

# Other overloads of the same dispatcher: slice assignment and deletion
v[0:2] = ["x", "y", "z"]
swig_check(list(v), ["x", "y", "z"])
v[-1] = "last"
swig_check(v[2], "last")
del v[0]
swig_check(list(v), ["y", "last"])
del v[0:1]
swig_check(list(v), ["last"])

# Control: plain container without a smart pointer
iv = IntVector()
iv.append(1)
iv.append(2)
iv[0] = 10
swig_check(iv[0], 10)
iv[0:2] = [7, 8, 9]
swig_check(list(iv), [7, 8, 9])
del iv[1]
swig_check(list(iv), [7, 9])

# Overloaded member dispatch with and without a smart pointer
sw = SmartWidget()
swig_check(sw.f(5), 1)
swig_check(sw.f(5, 6), 2)

pw = PlainWidget()
swig_check(pw.f(5), 1)
swig_check(pw.f(5, 6), 2)
