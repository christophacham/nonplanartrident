#!/bin/bash
set -e
export OPENBLAS_NUM_THREADS=1 VTK_SMP_MAX_THREADS=1 OMP_NUM_THREADS=1
python -u gen.py "$@" >"$3".log 2>&1
podman exec dd-cpap-check bash solve.sh "$3"
