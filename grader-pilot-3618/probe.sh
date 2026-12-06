#!/bin/bash
# Usage: probe.sh <label>   (run from the SWIG checkout root)
P=/tmp/claude-1000/-home-elliot-Documents-code-CodeTelemetry-oss-grader-pilots-round2-swig-3618-swig/770f24b3-702a-4911-ac49-13e1f149a6c3/scratchpad
OUT=$P/out-$1
rm -rf "$OUT"; mkdir -p "$OUT"
PYINC=$(python3-config --includes)
for f in p1_valid p2_missing_gt p3_garbage p4_missing_gt_eof; do
  ./preinst-swig -c++ -python -o "$OUT/${f}_wrap.cxx" -outdir "$OUT" "$P/$f.i" > "$OUT/$f.swig.txt" 2>&1
  echo "$f swig_exit=$?"
  sed 's/^/    /' "$OUT/$f.swig.txt"
done
if [ -f "$OUT/p1_valid_wrap.cxx" ]; then
  g++ -std=c++17 -fPIC -c $PYINC "$OUT/p1_valid_wrap.cxx" -o "$OUT/p1.o" > "$OUT/p1.gxx.txt" 2>&1
  echo "p1_valid g++_exit=$?"; head -20 "$OUT/p1.gxx.txt"
  grep -c "_wrap_" "$OUT/p1_valid_wrap.cxx"
  grep -o "_wrap_[A-Za-z0-9_]*" "$OUT/p1_valid_wrap.cxx" | sort -u
fi
