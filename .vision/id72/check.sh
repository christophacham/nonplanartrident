set -e
for k in E F G C;do python fixtures.py "r$1" "$k" > "check$1$k" 2>&1 & done;wait;tail -n6 check"$1"?
