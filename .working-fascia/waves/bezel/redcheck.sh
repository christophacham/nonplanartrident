set -e
python red.py
(cd red && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1)
python redthumb.py
(cd red && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$(realpath "../pack/H2S - two accent covers.3mf")" >final.log 2>&1 && head -10 plate_1.gcode && grep -E 'warning_message|return_code|support_toolpath_time' result.json)
