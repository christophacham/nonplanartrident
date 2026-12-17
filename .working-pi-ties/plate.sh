set -e
python -u backplate.py rimplate black
(cd rimplate && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1)
python rimicons.py
python rimproject.py
python rimverify.py
cd rimcheck
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$(realpath '../kit/H2S - curved front.3mf')" >check.log 2>&1
head -8 plate_1.gcode
grep -E 'warning_message|return_code|support_toolpath_time' result.json
