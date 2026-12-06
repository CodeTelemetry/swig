require_to_globs("lua_typemaps_overload_ext")

f = ExtFoo()
f.a = 0

assert(d_in(1.25) == 2.5)
assert(d_in(f) == -1)
assert(d_ref(1.5) == 6)
assert(d_ref(f) == -2)
assert(u_const(41) == 42)
assert(u_const(f) == 0)

assert(b_ptr(true) == 1)
assert(b_ptr(false) == 0)
assert(b_ptr(f) == -1)
assert(b_ref(true) == 1)
assert(b_ref(false) == 0)
assert(b_ref(f) == -1)

assert(i_inout(5) == 15)
assert(i_inout(f) == nil)
assert(f.a == 5)
assert(d_inout(1.5) == 4.5)
assert(d_inout(f) == nil)
assert(f.a == 7)
assert(b_inout(true) == false)
assert(b_inout(false) == true)
assert(b_inout(f) == nil)
assert(f.a == 9)
assert(b_inout_ref(true) == false)
assert(b_inout_ref(f) == nil)
assert(f.a == 11)

assert(nb(3) == "nb(int *INPUT)")
assert(nb(true) == "nb(bool *INPUT)")

assert(mix(1, f) == "mix(int *INPUT, ExtFoo *)")
assert(mix(f, 1) == "mix(ExtFoo *, int *INPUT)")

assert(not pcall(d_in, "not a number"))
assert(not pcall(b_ptr, 1))
