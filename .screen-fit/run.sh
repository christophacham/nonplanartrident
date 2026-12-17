set -e
$PY -u recess.py through >through.log 2>&1 & a=$!
$PY -u recess.py black >black.log 2>&1 & b=$!
wait $a && wait $b
cat through.log black.log
sed 's/t.area()>.02/t.area()>.00001/g' ../.working-pi-ties/checklayers.py |$PY - through >layers.log &
bash print.sh >print.log 2>&1 & p=$!
wait $p
wait
head -6 layers.log
tail -12 print.log
PYTHONPATH=../.working-pi-ties $PY ../.working-pi-ties/gauge.py rimcheck/plate_1.gcode full
