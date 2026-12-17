set -e
python -u finalplates.py "$1"
(cd "final$1"; flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1)
python -u decorate.py "$1"
cd "final$1"
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$(cat filename.txt)" >slicer.log 2>&1
head -7 plate_1.gcode
grep -E 'warning_message|return_code' result.json
