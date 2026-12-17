#!/bin/bash
set -e
for t in "$@";do
(cd slice$t && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1)
python studio.py "$t"
f=$(realpath release/$t.3mf)
mkdir -p verify$t
(cd verify$t && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$f" >run.log 2>&1 && head -11 plate_1.gcode && grep -E 'warning_message|return_code|total_used_g' result.json)
done
