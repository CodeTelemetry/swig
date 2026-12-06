%module(directors="1") pilot_dvl

%feature("director") Cb;

%exception Driver::callVoid {
  try {
    $action
  } catch (Swig::DirectorException &e) {
    sv_setsv(ERRSV, e.getNative());
    SWIG_fail;
  }
}

%inline %{
class Cb {
public:
  virtual ~Cb() {
  }
  virtual void run(int i) {
    (void)i;
  }
  virtual int value(int x) {
    return x;
  }
};

class Driver {
public:
  Driver() : cb(0) {
  }
  void set(Cb *c) {
    cb = c;
  }
  void callVoid(int n) {
    for (int i = 0; i < n; ++i)
      cb->run(i);
  }
  long sumValue(int n) {
    long s = 0;
    for (int i = 0; i < n; ++i)
      s += cb->value(i);
    return s;
  }
  long mixed(int n) {
    long s = 0;
    for (int i = 0; i < n; ++i) {
      cb->run(i);
      s += cb->value(i);
    }
    return s;
  }
private:
  Cb *cb;
};
%}
