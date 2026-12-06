%module p1_valid
%inline %{
#include <type_traits>
#include <vector>
template<bool B> struct S { int v; };
struct Value {
  template<typename T>
  Value(typename std::enable_if<std::is_standard_layout<T>::value && true>::type * = nullptr) { }
};
template<typename T>
typename std::enable_if<std::is_standard_layout<T>::value && true>::type f1(T) {}
template<typename T>
typename std::enable_if<(std::is_standard_layout<T>::value && true)>::type f2(T) {}
template<typename T>
typename std::enable_if<std::is_standard_layout<T>::value and true>::type f3(T) {}
S<true && true> s1;
S<(true && false)> s2;
void rv(std::vector<int> &&v) {}
template<typename T> struct Holder { T t; };
void hp(Holder<int&&> *h) {}
int after_all = 1;
%}
%template(S_tt) S<true && true>;
