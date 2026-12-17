set -e
until grep -q '^End' slots/12/solve.log 2>/dev/null; do sleep 8;done
python results.py slots > slots.out
for tag in B1 H1; do
 python external.py "$tag" >"$tag.log"
 podman exec -d hw-r2flow bash solve.sh "$tag"
done
