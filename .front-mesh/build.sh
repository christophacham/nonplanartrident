set -e
$PY make.py through > through.log 2>&1 & p1=$!
$PY make.py black > black.log 2>&1 & p2=$!
wait $p1 && wait $p2
cat through.log black.log
bash makeprint.sh >print.log 2>&1 &
sed 's/t.area()>.02/t.area()>.00001/g' ../.working-pi-ties/checklayers.py |$PY - through >layersTiny.log &
$PY -u check.py >verify.log 2>&1 &
$PY visual.py >render.log 2>&1 &
wait;cat verify.log;head -10 layersTiny.log;tail -9 print.log
