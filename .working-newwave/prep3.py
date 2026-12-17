from pathlib import Path
import os,zipfile,json
f=next(Path("original").glob("*.3mf"))
with zipfile.ZipFile(f) as prev,zipfile.ZipFile("plate/studio.3mf") as base,zipfile.ZipFile(Path("new")/f.name,'w',zipfile.ZIP_DEFLATED) as new:
 for name in base.namelist():
  if name in ['Metadata/plate_1.png','Metadata/plate_1_small.png']:continue
  blob=base.read(name)
  if name=='Metadata/project_settings.config':
   j=json.loads(blob)
   for key in ('machine_start_gcode','machine_end_gcode'):
    j[key]=''.join(line for line in j[key].splitlines(keepends=True) if not (line.lstrip().startswith('M1006') or ('sound' in line.lower() and line.lstrip().startswith(';'))))
   blob=json.dumps(j,ensure_ascii=False,indent=4).encode()
  assert b'M1006' not in blob
  new.writestr(name,blob)
 for name in ['Metadata/plate_1.png','Metadata/plate_1_small.png']:
  new.writestr(name,prev.read(name))
