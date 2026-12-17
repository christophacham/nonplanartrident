set -e
for i in 2 3 4;do python -u run.py "$i" >"build$i.log" 2>&1 & done
wait
head -n 6 build?.log
python -u conversion.py sample step > step.log 2>&1 &
python -u conversion.py validate > check.log 2>&1 &
wait
tail -n 8 step.log check.log
