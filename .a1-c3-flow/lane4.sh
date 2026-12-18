#!/bin/bash
cd "$(dirname "$0")"
v=$1; f80=c3_${v}_80_fine; b80=c3_${v}_80_base; b100=c3_${v}_100_base
solve() { ./foam.sh $1 'rm -rf processor*; checkMesh -constant > check.log 2>&1; decomposePar -force -latestTime > decomp.log 2>&1 && mpirun --allow-run-as-root -np 10 simpleFoam -parallel >> flow.log 2>&1; reconstructPar -latestTime > recon.log 2>&1; rm -rf processor*'; ../.venv/bin/python analyze.py $1 > run/$1.metrics.log 2>&1; echo "$1 done $(date +%T)"; }
solve $f80
solve $b80
t=$(ls -d run/$b80/[0-9]* | xargs -n1 basename | sort -n | tail -1)
for fld in U p k omega nut; do cp run/$b80/$t/$fld run/$b100/0/$fld; done
solve $b100
