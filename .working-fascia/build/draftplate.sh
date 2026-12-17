set -e
python -u simpletrial.py "$1"
python -u buildintegrated.py "$1"
cd "DFit$1"
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$PWD/studio.3mf" >check.log 2>&1
head -7 plate_1.gcode
grep -E 'return_code|warning_message|support_toolpath_time' result.json
