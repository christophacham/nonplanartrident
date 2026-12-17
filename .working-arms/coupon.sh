set -e
python sample.py
(cd slicetest && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1)
python thumbtest.py test
(cd verifytest && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$(realpath '../kit/H2S - two fit samples.3mf')" >final.log 2>&1 && head -10 plate_1.gcode && grep -E 'warning_message|return_code|support_toolpath_time|total_used_g' result.json)
