set -e
a="$1"
python -u "$2.py" "$a" >"$a.log" 2>&1
python checklayers.py "$a" >"$a-layers.log" &
sed "s/openrear.stl/$a.stl/g" openfit.py | python -u > "$a-fit.log" &
sed "s/'openrear'/'$a'/" openvol.py | python -u > "$a-vol.log" &
sed "s/'openrear'/'$a'/" openframe.py | python -u > "$a-frame.log" &
python anglesrear.py "$a" >"$a-angles.log" 2>&1 &
wait
head -14 "$a-layers.log";cat "$a-fit.log";head -4 "$a-frame.log";cat "$a-vol.log"
