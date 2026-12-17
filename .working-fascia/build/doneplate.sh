set -e
python -u done3mf.py "$1"
(cd "DDplate$1"; flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1)
python -u doneplates.py "$1"
cd "DDplate$1"
fn=$(realpath ../Direct/0*"- $1.3mf")
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$fn" >check.log 2>&1
head -7 plate_1.gcode
grep -E 'return_code|warning_message|support_toolpath_time' result.json
