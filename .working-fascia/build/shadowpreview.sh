set -e
for k in 2 3 4;do
 ( until [ -s "sunk${k}0.stl" ];do sleep 1;done;python -u preasures.py "$k" >"pmesh$k.log" 2>&1; if [ "$k" != "4" ];then python side_layers.py "pmesh$k" >"pm$k-layers.log";fi ) &
done
wait
head -6 pmesh?.log
