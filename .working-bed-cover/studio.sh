set -e
"$PY" project.py
mkdir -p check
(cd plate && flatpak run com.bambulab.BambuStudio --debug 4 --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1 || tail -12 export.log)
cp plate/studio.3mf "$OUT/H2S - Inside cover - one plate.3mf"
(cd check && flatpak run com.bambulab.BambuStudio --debug 4 --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$OUT/H2S - Inside cover - one plate.3mf" >run.log 2>&1 || tail -12 run.log)
head -10 check/plate_1.gcode
grep -E 'warning|return_code|support_toolpath_time|total_used_g|sparse_infill_density' check/result.json |head -18
