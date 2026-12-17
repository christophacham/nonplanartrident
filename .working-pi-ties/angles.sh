set -e
python options.py "$@"
for a in "$@";do
 (
 cd slice"$a"
 flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$PWD/project.3mf" >check.log 2>&1
 head -8 plate_1.gcode
 grep -E 'warning_message|return_code|support_toolpath_time' result.json
 cd ..
 sed "s|rimcheck/|slice$a/|g" rimspans.py |python -u >span"$a".log
 ) >"run$a.log" 2>&1 &
done;wait
