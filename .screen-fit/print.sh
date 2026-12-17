set -e
$PY -u - <<'PY'
from pathlib import Path
import numpy as np,trimesh as tr
kit=Path('kit')
exec(Path('../.working-pi-ties/files.py').read_text().split('from design import *')[1].split('def part')[0])
orient(tr.load('through.stl'),'Front - one color.stl',42.5)
PY
sed -e 's/Front with internal Pi ties/Mesh and 5 inch Display 2/g' -e "s/'classic'/'classic','bridge_angle':'88'/g" ../.working-pi-ties/backplate.py > plate.py
$PY plate.py rimplate black
export OUT="$PWD/rimplate"
$PY ../.working-wago413/quiet_project.py
(cd rimplate && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1)
$PY ../.working-pi-ties/rimicons.py
$PY ../.working-pi-ties/rimproject.py
export OUT="$PWD/kit"
$PY ../.working-wago413/quiet_project.py
sed -e "s/252254/$(awk '/relieved/{print int($5)}' through.log)/g" ../.working-pi-ties/rimverify.py | $PY
(cd rimcheck && flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$(realpath '../kit/H2S - curved front.3mf')" >check.log 2>&1)
head -8 rimcheck/plate_1.gcode
grep -E 'warning_message|return_code|support_toolpath_time|total_used_g' rimcheck/result.json
$PY ../.working-pi-ties/rimspans.py >span.log
