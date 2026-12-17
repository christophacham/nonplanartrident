set -e
for k in E F G C;do python get.py "$1" "$k" > "m$1$k" 2>&1 & done;wait;tail -n5 m"$1"?
