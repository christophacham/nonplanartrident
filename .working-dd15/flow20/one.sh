#!/bin/bash
set -e
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VTK_SMP_MAX_THREADS=1
echo "$(date +%T) start $1"
python prep.py "$1" "$2" >"$1.log" 2>&1
podman exec dd20-fan-test bash solve.sh "$1"
python analysis.py "$1"
