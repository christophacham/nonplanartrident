set -e
py=../.working-dd15/venv/bin/python
$py -u proto.py >p3.log 2>&1
for p in Fit Fine Graphite Red;do bash slicetest.sh $p >$p.log 2>&1;done
mkdir -p Plate
$py finishplates.py >fm.log
for p in Fit Fine Graphite Red;do bash reslice.sh $p >$p.repeat 2>&1;done
