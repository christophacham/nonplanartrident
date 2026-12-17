from pathlib import Path
import json, os, zipfile
path=next(Path(os.environ['OUT']).glob('*.3mf'))
with zipfile.ZipFile(path) as old, zipfile.ZipFile('clean.3mf','w',zipfile.ZIP_DEFLATED) as new:
 for name in old.namelist():
  blob=old.read(name)
  if name=='Metadata/project_settings.config':
   j=json.loads(blob)
   for key in ('machine_start_gcode','machine_end_gcode'):
    j[key]=''.join(line for line in j[key].splitlines(keepends=True) if not (line.lstrip().startswith('M1006') or ('sound' in line.lower() and line.lstrip().startswith(';'))))
   blob=json.dumps(j,ensure_ascii=False,indent=4).encode()
  assert b'M1006' not in blob
  new.writestr(name,blob)
Path('clean.3mf').replace(path)
