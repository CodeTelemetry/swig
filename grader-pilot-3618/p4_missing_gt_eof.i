%module p4_missing_gt_eof
template<bool B> struct S {};
S<true && false x;
