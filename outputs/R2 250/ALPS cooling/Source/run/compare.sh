set -e
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python -B match.py "$@" > "Match$1.log"
cd ..
bash solve.sh "Match$1"
