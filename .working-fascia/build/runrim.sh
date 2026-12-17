set -e
python -u wideland.py rimblack >rimblack.log 2>&1
python -u backplate.py rimplate rimblack >rimplate.log
(cd rimplate && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" > export.log 2>&1)
sed 's/b06p/rimplate/g;s/b06black/rimblack/g' rearicons.py >rimicons.py
python rimicons.py
sed 's/b06p/rimplate/g;s/rearpack/rimpack/g' rearpackage.py >rimproject.py
python rimproject.py
sed 's/rearpack/rimpack/g;s/251145/252738/g' rearverify.py >rimverify.py
python rimverify.py
cd rimcheck
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$(realpath '../rimpack/H2S - curved front.3mf')" >check.log 2>&1
head -11 plate_1.gcode
tail -2 check.log
grep -E 'warning_message|return_code' result.json
