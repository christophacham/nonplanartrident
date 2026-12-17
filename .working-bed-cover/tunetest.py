import json,zipfile
from pathlib import Path
for name,x in [('more',dict(wall_loops='5')),('gy',dict(sparse_infill_density='32%')),('narrow',dict(detect_narrow_internal_solid_infill='0')),('four',dict(sparse_infill_density='26%',bottom_shell_layers='6',top_shell_layers='6'))]:
 d=Path('try'+name)
 d.mkdir(exist_ok=True)
 with zipfile.ZipFile('plate/studio.3mf') as src,zipfile.ZipFile(d/'test.3mf','w',zipfile.ZIP_DEFLATED) as z:
  for f in src.namelist():
   content=src.read(f)
   if 'project_settings' in f:
    j=json.loads(content);j.update(x);j['different_settings_to_system'][0]+=';'+';'.join(x);content=json.dumps(j)
   z.writestr(f,content)
