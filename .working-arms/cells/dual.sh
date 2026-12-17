set -e
python dual.py "$@"
s="${1}_${2}"
f="slice$s"
(cd "$f" && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$PWD/front.3mf" >go.log 2>&1 && head -9 plate_1.gcode && grep -E 'warning_message|return_code|support_toolpath_time|total_used_g|sparse_infill_density' result.json)
python tracks.py "$s"
python studyload.py 1.9 1.5 "$s"
