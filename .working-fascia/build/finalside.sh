set -e
python flankplates.py "$1"
cd "flushplate$1"
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$(realpath "../flankpack/H2S - $1 skirt.3mf")" >final.log 2>&1
head -10 plate_1.gcode
grep -E 'warning_message|return_code|support_toolpath_time' result.json
