set -e
source /tmp/alpsfoam/env.sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY="$PWD/../../.working-dd15/venv/bin/python"
"$PY" -u generator.py "$1" "$2" 160 0 "$3" "$4"
cd "$1"
checkMesh > check.log 2>&1
grep -E "Mesh OK|Failed|Max non-orth" check.log
simpleFoam > flow.log 2>&1
cd ..
"$PY" -u analyze.py "$1"
