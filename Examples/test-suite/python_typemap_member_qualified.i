%module python_typemap_member_qualified

// Issue #2056: qualified in typemaps for member variable setters (test-only overlay for PR #3427 verification)
%typemap(in)  int v       "$1 = 22;"
%typemap(in)  int A::v    "$1 = 11;"
%typemap(out) int A::v    "$result = PyLong_FromLong($1 + 1000);"
%typemap(in)  int N::C::v "$1 = 33;"

%inline %{
struct A {
  int v;
  int w;
  int get_param(int v) {
    return v;
  }
};

struct B {
  int v;
  int w;
};

int free_param(int v) {
  return v;
}

namespace N {
  struct C {
    int v;
  };
}
%}
