%module(directors="1") self_return_identity

%feature("director") DirCounter;
%newobject Counter::Clone;

%inline %{
static int counter_live = 0;

class Counter {
public:
  Counter(int n = 0) : n(n) {
    ++counter_live;
  }
  Counter(const Counter& other) : n(other.n) {
    ++counter_live;
  }
  virtual ~Counter() {
    --counter_live;
  }
  Counter& Inc() {
    ++n;
    return *this;
  }
  Counter& Inc(int k) {
    n += k;
    return *this;
  }
  Counter* IncPtr() {
    ++n;
    return this;
  }
  const Counter& Self() const {
    return *this;
  }
  Counter& Other(Counter& o) {
    return o;
  }
  Counter* OtherPtr(Counter* o) {
    return o;
  }
  Counter* Clone() const {
    return new Counter(n);
  }
  static Counter& Global() {
    static Counter g(100);
    return g;
  }
  int get_n() const {
    return n;
  }
  static int live() {
    return counter_live;
  }
private:
  int n;
};

class DerivedCounter : public Counter {
public:
  DerivedCounter(int n = 0) : Counter(n) {}
  int twice() const {
    return 2 * get_n();
  }
};

class DirCounter {
public:
  DirCounter(int n = 0) : n(n) {}
  virtual ~DirCounter() {}
  DirCounter& Inc() {
    ++n;
    return *this;
  }
  virtual int get() const {
    return n;
  }
private:
  int n;
};
%}
