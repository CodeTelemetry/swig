%module cpp11_shared_ptr_container_dispatch

// Grader pilot overlay for issue 952 / PR 3488: smart pointer and plain controls

#if defined(SWIGC) || defined(SWIGJAVA) || defined(SWIGCSHARP) || defined(SWIGPYTHON) || defined(SWIGD) || defined(SWIGOCTAVE) || defined(SWIGRUBY) || defined(SWIGR) || defined(SWIGLUA)
#define SHARED_PTR_WRAPPERS_IMPLEMENTED
#endif

%inline %{
#include <memory>
#include <string>
#include <vector>
%}

#if defined(SHARED_PTR_WRAPPERS_IMPLEMENTED)
%include <std_string.i>
%include <std_vector.i>
%include <std_shared_ptr.i>
%shared_ptr(std::vector<std::string>)
%shared_ptr(SmartWidget)
%template(StringVector) std::vector<std::string>;
%template(IntVector) std::vector<int>;
#endif

%inline %{
struct SmartWidget {
  int f(int) { return 1; }
  int f(int, int) { return 2; }
};

struct PlainWidget {
  int f(int) { return 1; }
  int f(int, int) { return 2; }
};
%}
