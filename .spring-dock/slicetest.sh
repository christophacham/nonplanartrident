set -e
p=$1
../.working-dd15/venv/bin/python -B slicing.py "$p"
cd "$p"
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" > export.log 2>&1
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$PWD/studio.3mf" > check.log 2>&1
grep -E 'warning|return_code|support_toolpath_time|total_used_g|sparse_infill_density' result.json |head -20
