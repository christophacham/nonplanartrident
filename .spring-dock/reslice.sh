set -e
p=$1
cd Plate/"$p"
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$PWD/check.3mf" > check.log 2>&1
grep -E 'warning|return_code|total_used_g' result.json |head -8
grep 'error' check.log|head -2
head -7 plate_1.gcode
grep -c '^M1006' plate_1.gcode || true
