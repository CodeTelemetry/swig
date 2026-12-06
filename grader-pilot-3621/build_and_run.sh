#!/bin/sh
# Usage: build_and_run.sh <swig checkout> <output dir>
# Generates the pilot_dvl Perl director bindings with the checkout's preinst-swig,
# compiles them, and runs the runme in a disposable perl process.
set -u
SRC=$(cd "$1" && pwd)
OUT=$2
FIX=$(cd "$(dirname "$0")" && pwd)
rm -rf "$OUT"
mkdir -p "$OUT"
cp "$FIX/pilot_dvl.i" "$FIX/pilot_dvl_runme.pl" "$OUT/"
cd "$OUT" || exit 90
"$SRC/preinst-swig" -perl5 -c++ pilot_dvl.i || exit 91
CORE=$(perl -MConfig -e 'print "$Config{archlibexp}/CORE"')
CCF=$(perl -MConfig -e 'print $Config{ccflags}')
g++ -shared -fPIC -O0 -g $CCF -I"$CORE" pilot_dvl_wrap.cxx -o pilot_dvl.so || exit 92
grep -n 'call_method("run"' pilot_dvl_wrap.cxx
perl -I. pilot_dvl_runme.pl
rc=$?
echo "runme exit status: $rc"
exit $rc
