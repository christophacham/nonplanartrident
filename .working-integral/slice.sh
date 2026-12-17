#!/bin/bash
set -e
python slicing.py "$@"
cd slice"$1"
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$PWD/front.3mf" >run.log 2>&1
head -11 plate_1.gcode
grep -E 'warning_message|return_code|support_toolpath_time|total_used_g' result.json|cut -c1-120
