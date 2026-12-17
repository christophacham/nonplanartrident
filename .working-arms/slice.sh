set -e
for s in "$@"; do
python plate.py "$s"
(cd "slice$s" && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$PWD/front.3mf" >run.log 2>&1 && head -10 plate_1.gcode && grep -E 'warning_message|return_code|support_toolpath_time|total_used_g' result.json)
done
