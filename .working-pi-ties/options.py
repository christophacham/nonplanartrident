import zipfile,json,sys,os
from pathlib import Path
for a in sys.argv[1:]:
 root=Path('slice'+a);root.mkdir(exist_ok=True)
 with zipfile.ZipFile('kit/H2S - curved front.3mf') as z,zipfile.ZipFile(root/'project.3mf','w',zipfile.ZIP_DEFLATED) as out:
  for n in z.namelist():
   data=z.read(n)
   if n=='Metadata/project_settings.config':
    d=json.loads(data);d['bridge_angle']=a;d['different_settings_to_system'][0]+=';bridge_angle';data=json.dumps(d,indent=2)
   out.writestr(n,data)
