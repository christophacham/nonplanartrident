set -e
t="$1"
bash slice.sh "$t"
python fast.py 1.9 1.5 "$t"
