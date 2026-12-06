require("cpp11_shared_ptr_container_dispatch")

local m = cpp11_shared_ptr_container_dispatch

local sw = m.SmartWidget()
assert(sw:f(5) == 1, "SmartWidget f(int) fail")
assert(sw:f(5, 6) == 2, "SmartWidget f(int, int) fail")

local pw = m.PlainWidget()
assert(pw:f(5) == 1, "PlainWidget f(int) fail")
assert(pw:f(5, 6) == 2, "PlainWidget f(int, int) fail")
