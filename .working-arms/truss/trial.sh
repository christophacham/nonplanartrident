set -e
tag=$1
bash slice.sh "$tag"
python studyload.py "${2:-1.9}" 1.5 "$tag"
