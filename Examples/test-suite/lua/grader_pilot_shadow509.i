%module grader_pilot_shadow509

%include <typemaps.i>

%inline %{
int s_num(int *INPUT) { return 1; }
int s_num(double *INPUT) { return 2; }

int s_bool(bool &INPUT) { return 1; }
int s_bool(bool *INPUT) { return 2; }
%}
