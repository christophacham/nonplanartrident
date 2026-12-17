set -e
export OUT="$D/Direct"
"$PY" kit.py Rear
(cd DDplateRear && flatpak run com.bambulab.BambuStudio --debug 4 --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1)
"$PY" th.py Rear
"$PY" "$BASE/.working-wago413/quiet_project.py"
(cd DDplateRear && flatpak run com.bambulab.BambuStudio --debug 4 --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$OUT/03 - Rear.3mf" >run.log 2>&1)
head -8 DDplateRear/plate_1.gcode;grep -E 'warning|return_code|support_toolpath_time|total_used_g' DDplateRear/result.json |head -12
