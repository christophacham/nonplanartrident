set -e
for s in "$@";do
 bash slice.sh "$s"
 f="${s//:/_}"
 python tracks.py "$f"
 python studyload.py 1.9 1.5 "$f"
done
