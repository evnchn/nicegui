#!/usr/bin/env bash
# run() from test_startup.sh on planted cases: name, expected result
sed '/^check main.py/,$d' test_startup.sh > /tmp/fn.sh; source /tmp/fn.sh; set +e
cd probe
for c in ok:0 http500:1 late1:1 late6:1 stubborn:1; do
  t=$(date +%s.%N); (run "${c%:*}.py") > /tmp/out 2>&1; r=$?
  printf 'PLANTED %s rc=%s want=%s %.1fs leftover=%s\n' "${c%:*}" $r "${c#*:}" "$(echo "$(date +%s.%N)-$t"|bc)" "$(pgrep -fc "probe|${c%:*}.py")"
done
pkill -9 -f stubborn.py
sleep 1
exit 0
