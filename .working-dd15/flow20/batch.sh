#!/bin/bash
set -e
for n in "$@";do
 if [ ! -f "$n/flow.log" ];then 
  echo $n
  python prep.py "$n" 150 >"$n.log" 2>&1
  podman exec -d dd20-fan-test bash solve.sh "$n"
 fi
done
