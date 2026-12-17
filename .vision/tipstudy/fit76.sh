set -e
python fitplate76.py "$1"
cd p76"$1"
flatpak run com.bambulab.BambuStudio --debug 4 --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1 || { tail -15 export.log;exit 1; }
flatpak run com.bambulab.BambuStudio --debug 4 --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$PWD/studio.3mf" >slice.log 2>&1 || { tail -15 slice.log;exit 1; }
head -9 plate_1.gcode;grep -E 'warning|return_code|support_toolpath_time|total_used_g' result.json|head -18
cp studio.3mf "../../../outputs/R2 250/76 One-piece nozzle cover/H2S - $1.3mf"
