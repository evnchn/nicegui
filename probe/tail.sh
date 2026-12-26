#!/usr/bin/env bash
# the unchanged script from main, with timestamps
set -e
export TRACE_ROOT=$PWD TRACE_DIR=/tmp/trace PYTHONPATH=$PWD/probe/trace; mkdir -p $TRACE_DIR
git show 587badcf3:test_startup.sh > traced.sh
python3 - <<'P'
s = open('traced.sh').read()
a = '    local pid=$!\n'
assert s.count(a) == 1
s = s.replace(a, a + '    date +%s.%N > "$TRACE_DIR/$TRACE_NAME.start"\n')
a = '    pwd\n'
assert s.count(a) == 1
s = s.replace(a, a + '    export TRACE_NAME=$(basename "$PWD"); rm -f "$TRACE_DIR/$TRACE_NAME".*\n')
a = '> "$request_output_file" 2>&1 || exitcode=1\n'
assert s.count(a) == 1
s = s.replace(a, a + '        date +%s.%N > "$TRACE_DIR/$TRACE_NAME.checked"\n')
open('traced.sh', 'w').write(s)
P
bash traced.sh > /tmp/traced.out 2>&1 || { tail -40 /tmp/traced.out; exit 1; }
