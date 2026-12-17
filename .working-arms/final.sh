set -e
for s in red y; do
(cd "slice$s" && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1)
python platefinal.py "$s"
f=$(realpath kit/H2S*"$([ "$s" = y ] && echo arms || echo caps)".3mf)
mkdir -p "verify$s"
(cd "verify$s" && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$f" >final.log 2>&1 && head -10 plate_1.gcode && grep -E 'warning_message|return_code|support_toolpath_time|total_used_g' result.json)
done
