from pathlib import Path
import json,zipfile,xml.etree.ElementTree as ET,numpy as np,trimesh as tr
folder=Path('../outputs/R2 250/Crossbow C unified')
def clean(infile,outfile):
 with zipfile.ZipFile(infile)as f,zipfile.ZipFile(outfile,'w',zipfile.ZIP_DEFLATED)as z:
  assert f.testzip()==None
  for k in f.namelist():
   v=f.read(k)
   if k=='Metadata/project_settings.config':
    d=json.loads(v)
    for key in ('machine_start_gcode','machine_end_gcode'):
     assert not any(key in item for item in d['different_settings_to_system'])
     d[key]=''.join(line for line in d[key].splitlines(keepends=True) if not line.strip().startswith('M1006'))
    v=json.dumps(d,indent=2).encode()
   if k.startswith("3D/Objects/") and k.endswith(".model"):
    xml=ET.fromstring(v)
    a=tr.Trimesh([(float(o.get("x")),float(o.get("y")),float(o.get("z"))) for o in xml.findall(".//{*}vertex")],[(int(o.get("v1")),int(o.get("v2")),int(o.get("v3")))for o in xml.findall(".//{*}triangle")])
    print(k,a.is_volume,round(a.volume,3))
    assert a.is_volume and len(a.split())==1
   assert b'M1006' not in v and not k.endswith('.gcode')
   z.writestr(k,v)
if __name__=='__main__':
 for p in ['Fit','Fine','Graphite','Red']:
  if not Path(p+'/studio.3mf').exists():continue
  out=Path('Plate')/p;out.mkdir(exist_ok=True)
  clean(p+'/studio.3mf',out/'check.3mf')
