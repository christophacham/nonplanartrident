python rimverify.py
cd rimcheck
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$(realpath '../rimpack/H2S - curved front.3mf')" >check.log 2>&1
head -11 plate_1.gcode
tail -2 check.log
grep -E 'warning_message|return_code' result.json
