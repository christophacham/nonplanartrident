set -e
python -u makeopen.py
python prepareopen.py openplate -35 '{"support_on_build_plate_only":"1"}'
bash ../runBambu.sh openplate
python oplates.py
python oproject.py
mkdir -p opencheck
cd opencheck
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$(realpath '../openpack/H2S - curved front.3mf')" > check.log 2>&1
head -10 plate_1.gcode
