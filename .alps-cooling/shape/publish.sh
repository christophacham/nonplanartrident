set -e
cd "$(dirname "$0")"
PY=../../.working-dd15/venv/bin/python
export OPENBLAS_NUM_THREADS=1
"$PY" -B deliver.py "$1" > "$1-export.log" 2>&1
"$PY" -B audit.py "$1" >"audit$1.log" 2>&1
cat "$1-export.log" "audit$1.log"
