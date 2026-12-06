// Grader pilot overlay (not upstream): issue #2671 scenarios, valid on base and PR head.

%module(directors="1") director_stale_error_2671

%feature("director") Handler;

%feature("director:except") %{
  if ($error != NULL) {
    throw Swig::DirectorMethodException();
  }
%}

// Documented propagation pattern (Doc/Manual/Python.html, director exceptions).
%exception Invoker::call_propagate {
  try {
    $action
  } catch (Swig::DirectorException &) {
    SWIG_fail;
  }
}

%inline %{
class Handler {
public:
  virtual ~Handler() {}
  virtual int handle(int value) {
    return value * 2;
  }
};

class Invoker {
  Handler *handler;
public:
  Invoker(Handler *h) : handler(h) {}

  int call_propagate(int value) {
    return handler->handle(value);
  }

  int call_catch_director(int value) {
    try {
      return handler->handle(value);
    } catch (Swig::DirectorException &) {
      return -1;
    }
  }

  int call_catch_all(int value) {
    try {
      return handler->handle(value);
    } catch (...) {
      return -2;
    }
  }

  int call_catch_pyerr_clear(int value) {
    try {
      return handler->handle(value);
    } catch (Swig::DirectorException &) {
      PyErr_Clear();
      return -3;
    }
  }
};
%}
