%module p2_missing_gt
template<bool B> struct S {};
int foo(S<true && false);
