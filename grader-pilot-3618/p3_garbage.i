%module p3_garbage
template<bool B> struct S {};
void g(S<&& >* p);
void h(S<true && ) ]>* p);
int after_garbage = 1;
