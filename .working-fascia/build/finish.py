import json,shutil,zipfile,os,re
from pathlib import Path
from xml.etree import ElementTree as ET
out=Path('../../outputs/R2 250/Curved front')
for name in ['51B Curved front and feet.step','Curved front - installed.step','R2 curved front - five parts.step']:
 if (out/name).exists() and not Path('precheck-'+name).exists():shutil.move(str(out/name),'precheck-'+name)
for f,n in [('checked.step','R2 curved front - five parts.step'),('Inside.png','USB guide.png'),('Route.png','USB paths.png'),('../flush/final/builtview.png','Installed.png'),('../flush/final/builtjoint.png','Corner.png'),('../flush/final/builtface.png','Front.png')]:
 shutil.copyfile(f,out/n)
for src,to,icons in [('production','H2S - curved front','production'),('corners','H2S - black corners','pairplate')]:
 f=Path(src)
 report=json.loads((f/'result.json').read_text())
 assert report['return_code']==0
 with zipfile.ZipFile(f/'studio.3mf') as z,zipfile.ZipFile(out/(to+'.3mf'),'w',zipfile.ZIP_DEFLATED) as dest:
  for item in z.namelist():
   assert not item.endswith('.gcode')
   dest.writestr(item,z.read(item))
  for size in ['','_small']:
   name='plate_1'+size+'.png'
   dest.write(Path(icons)/name,'Metadata/'+name)
 with zipfile.ZipFile(out/(to+'.3mf')) as z:
  assert z.testzip()==None
  for k in z.namelist():
   if k.endswith('.model'):ET.fromstring(z.read(k))
  print(to,len(z.namelist()))
 with open(f/'plate_1.gcode') as inp:
  run=False;xy=[]
  for s in inp:
   if s.startswith('; CHANGE_LAYER'):
    if run:break
    run=True
   if run and s.startswith(('G0 ','G1 ')) and ' E' in s:
    match=re.search('X([-0-9.]+) Y([-0-9.]+)',s)
    if match:xy.append((float(match[1]),float(match[2])))
  if xy:
   x,y=zip(*xy);print('brim',min(x),max(x),min(y),max(y))
p=out.parent/'Read me.md'
s=p.read_text()
if '## Selected front skirt design' in s:
 s=s[:s.index('## Selected front skirt design')]+'''## Curved front and USB routing

[Current front and fit notes](Curved%20front/Read%20me.md) · [Print package](R2%20curved%20front%20-%20H2S.zip) · [Edit the front in Onshape](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/372e940e246e6f68dff38405)

In folder 50, the feature **R2 curved front and corners** in 51 uses **51B Curved front and feet**. The 51A Feature Studio controls the final frame clearances, accent and matching corner bodies. The four cable paths and inset display remain in 52. Print the front and both black corners together as a set. Reuse the red foot pads.

The [V3 slim front](Slim%20front/Read%20me.md) and [design comparison](Front%20skirt%20proposal/Compare.html) are historical references. The numbered STEP files at the root remain the original imports.

'''+s[s.index('## Change the print colors'):]
 p.write_text(s)
