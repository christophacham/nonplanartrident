set -e
for t in "$@";do
 f="slice$t"
 python -c "from prepare import plate;plate('$t',4,5,0)"
 (cd "$f" && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$PWD/front.3mf" >go.log 2>&1 && head -8 plate_1.gcode && grep -E 'warning_message|return_code|support_toolpath_time|total_used_g|sparse_infill_density' result.json)
done
