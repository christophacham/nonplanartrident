set -e
mkdir -p Plate
for p in Fit Fine Graphite Red;do bash slicetest.sh $p >$p.log 2>&1;done
../.working-dd15/venv/bin/python -B finishplates.py >fm.log
for p in Fit Fine Graphite Red;do bash reslice.sh $p >$p.repeat 2>&1;done
