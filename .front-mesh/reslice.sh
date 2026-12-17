sed -e 's/252254/229866/g' ../.working-pi-ties/rimverify.py | $PY
(cd rimcheck && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$(realpath '../kit/H2S - curved front.3mf')" >check.log 2>&1)
head -8 rimcheck/plate_1.gcode
grep -E 'warning_message|return_code|support_toolpath_time|total_used_g' rimcheck/result.json
$PY ../.working-pi-ties/rimspans.py >span.log
