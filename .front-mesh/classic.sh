set -e
mkdir -p classic2
$PY - <<'PY'
import zipfile,json
with zipfile.ZipFile('kit/H2S - curved front.3mf') as src,zipfile.ZipFile('classic2/front.3mf','w',zipfile.ZIP_DEFLATED) as dest:
 for f in src.namelist():
  b=src.read(f)
  if f.endswith('project_settings.config'):
   j=json.loads(b);j['wall_generator']='classic';b=json.dumps(j).encode()
  dest.writestr(f,b)
PY
(cd classic2 && flatpak run com.bambulab.BambuStudio --debug 4 --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$PWD/front.3mf" >check.log 2>&1; grep -E "warning_message|return_code|total_used_g|support_toolpath_time" result.json;head -6 plate_1.gcode;grep 'error]' check.log|tail -8)
sed 's|rimcheck/|classic2/|g' ../.working-pi-ties/rimspans.py | $PY -u >spanclassic.log
PYTHONPATH=../.working-pi-ties $PY ../.working-pi-ties/gauge.py classic2/plate_1.gcode full
