set -e
$PY -u geom.py > build4.log 2>&1
$PY -u audit.py > audit4.log 2>&1 &
$PY -u -c 'from qc import *; sweep()' > sweep4.log 2>&1 &
$PY -u stages.py > stages4.log 2>&1
SPP=12 /tmp/r2-render-dec15/bin/python studio.py loom away together pickup upLift upTray > studio4.log 2>&1
wait
tail -3 studio4.log
