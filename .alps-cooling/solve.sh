#!/bin/bash
set -e
cd "$(dirname "$0")"
if [[ -f /tmp/alpsfoam/env.sh ]]; then source /tmp/alpsfoam/env.sh;fi
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VTK_SMP_MAX_THREADS=1
PY="$PWD/../.working-dd15/venv/bin/python"
cd run
if ! test -f "$1/system/controlDict"; then "$PY" -Bu gen.py "$@" > "$1.log" 2>&1; fi
cd "$1"
checkMesh > check.log 2>&1
simpleFoam > flow.log 2>&1
