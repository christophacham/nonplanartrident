set -e
dest="$PWD/../../outputs/R2 250/Curved front/H2S - $2.3mf"
mkdir -p "$1";cd "$1"
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$dest" > check.log 2>&1
head -8 plate_1.gcode;grep 'return_code' result.json;tail -2 check.log
