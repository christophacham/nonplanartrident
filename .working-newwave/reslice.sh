set -e
export OUT="$D/new"
mkdir -p trial
"$PY" -B - <<'PY'
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json,re,os
with ZipFile(next(Path('new').glob('*.3mf'))) as org, ZipFile('trial/test.3mf','w',ZIP_DEFLATED)as dest:
 for n in org.namelist():
  b=org.read(n)
  if n in ['3D/3dmodel.model','Metadata/model_settings.config']:
   for t in re.findall(r'transform="([^"]+)"',b.decode()):
    c=t.split()
    if len(c)==12 and abs(float(c[9])-170)<.1 and abs(float(c[10])-79)<.1:
     c[9]='169.5';c[10]='78.25'; b=b.replace(t.encode(),' '.join(c).encode());print('changed offset',n)
  dest.writestr(n,b)
PY
cd trial
flatpak run com.bambulab.BambuStudio --debug 4 --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$PWD/test.3mf" >run.log 2>&1
head -8 plate_1.gcode;grep '\[error\]' run.log|cut -c70-133|sort|uniq -c|head
