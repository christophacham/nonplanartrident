set -e

for t in "$@";do
 case "$t" in
 K) plate="four-wall truss arms";;
 V_Lite) plate="Light arms";;
 V_Mid) plate="Balanced arms";;
 V_D) plate="Standard arms";;
 Kred) plate="three red caps";;
 Ktest) plate="two fit samples";;
 esac
 echo "$plate"
 (cd "slice$t" && flatpak run com.bambulab.BambuStudio --debug 4 --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1)
 python kthumb.py "$t"
 mkdir -p "check$t"
 f=$(realpath "kitK/H2S - $plate.3mf")
 (cd "check$t" && flatpak run com.bambulab.BambuStudio --debug 4 --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$f" >run.log 2>&1 && head -9 plate_1.gcode && grep -E 'warning_message|return_code|support_toolpath_time|total_used_g|sparse_infill_density' result.json)
done
