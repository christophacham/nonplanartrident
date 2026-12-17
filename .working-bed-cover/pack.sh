set -e
export LP_NUM_THREADS=4 VTK_SMP_MAX_THREADS=4
"$PY" renders.py s >installed.log 2>&1 & sc=$!
"$PY" renders.py p >platepic.log 2>&1
mkdir -p final
(cd final && flatpak run com.bambulab.BambuStudio --debug 4 --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$OUT/H2S - Inside cover - one plate.3mf" >run.log 2>&1)
head -10 final/plate_1.gcode
grep -E 'warning_message|return_code|support_toolpath_time|total_used_g|sparse_infill_density' final/result.json |head -15; grep '\[error\]' final/run.log|cut -c70-179|sort|uniq -c
wait $sc
