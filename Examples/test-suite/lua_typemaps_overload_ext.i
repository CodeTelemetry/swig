%module lua_typemaps_overload_ext

%include <typemaps.i>

%inline %{
struct ExtFoo {
  int a;
};

double d_in(double *INPUT) { return *INPUT * 2; }
double d_in(ExtFoo *f) { return -1; }

double d_ref(double &INPUT) { return INPUT * 4; }
double d_ref(ExtFoo *f) { return -2; }

unsigned int u_const(const unsigned int *INPUT) { return *INPUT + 1; }
unsigned int u_const(ExtFoo *f) { return 0; }

int b_ptr(bool *INPUT) { return *INPUT ? 1 : 0; }
int b_ptr(ExtFoo *f) { return -1; }

int b_ref(bool &INPUT) { return INPUT ? 1 : 0; }
int b_ref(ExtFoo *f) { return -1; }

void i_inout(int &INOUT) { INOUT += 10; }
void i_inout(ExtFoo *f) { f->a = 5; }

void d_inout(double *INOUT) { *INOUT *= 3; }
void d_inout(ExtFoo *f) { f->a = 7; }

void b_inout(bool *INOUT) { *INOUT = !*INOUT; }
void b_inout(ExtFoo *f) { f->a = 9; }

void b_inout_ref(bool &INOUT) { INOUT = !INOUT; }
void b_inout_ref(ExtFoo *f) { f->a = 11; }

const char *nb(int *INPUT) { return "nb(int *INPUT)"; }
const char *nb(bool *INPUT) { return "nb(bool *INPUT)"; }

const char *mix(int *INPUT, ExtFoo *f) { return "mix(int *INPUT, ExtFoo *)"; }
const char *mix(ExtFoo *f, int *INPUT) { return "mix(ExtFoo *, int *INPUT)"; }
%}
