set -e
for k in 2 3;do
 ( until [ -s "inset${k}0.stl" ];do sleep 1;done;python -u preagain.py "$k" >"trymesh$k.log" 2>&1; if [ "$k" != "4" ];then python side_layers.py "trymesh$k" >"pm2x$k-layers.log";fi ) &
done
wait
head -6 trymesh?.log
