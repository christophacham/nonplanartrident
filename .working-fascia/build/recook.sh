set -e
python -u plateclean.py cleaned -35 '{"support_on_build_plate_only":"1"}'
(cd cleaned;flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" > export.log 2>&1)
sed 's#openplate/studio.3mf#cleaned/studio.3mf#' oproject.py > cleanproject.py
python cleanproject.py
sed 's/assert t.is_volume/assert t.is_volume and t.nondegenerate_faces().all() and t.unique_faces().all()/' checkplate.py > finalplate.py
python finalplate.py
mkdir -p recheck
cd recheck
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$(realpath '../openpack/H2S - curved front.3mf')" > check.log 2>&1
head -10 plate_1.gcode
cat check.log | tail -4
