set -e
$PY plate.py Fit
cd Fit
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1
$PY - <<'PY'
from pathlib import Path
import os
exec(Path('../../.screw39/finishplates.py').read_text().split("if __name__")[0])
clean('studio.3mf',Path(os.environ['OUT'])/'39F M3 - H2S ASA.3mf')
PY
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$OUT/39F M3 - H2S ASA.3mf" >check.log 2>&1
grep -E 'warning|return_code|support_toolpath_time|total_used_g|sparse_infill_density|prediction' result.json |head -20
grep 'error' check.log|head -4
head -9 plate_1.gcode
