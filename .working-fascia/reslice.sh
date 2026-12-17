set -e
mkdir -p "validate-$1"
path=$(realpath "../outputs/R2 250/Slim front/H2S - $2.3mf")
cd "validate-$1"
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$path" > log 2>&1
cat log;head -12 plate_1.gcode
