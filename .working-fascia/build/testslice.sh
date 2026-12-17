set -e
python -u backplate.py "$1" "$2"
bash ../runBambu.sh "$1"
head -8 "$1/plate_1.gcode"
grep -A14 '"feature_type_times"' "$1/result.json"
