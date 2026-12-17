from clean import *
import numpy as np, json, re, csv
from urllib.parse import unquote
s=Path('release42.py').read_text()
code='''"""Fixed loom keeper for the four-wall lift. Run with CadQuery 2.8.
Millimeters in Trident R2 Main coordinates. The installed CPAP cable center is X -165.5 at the clip.
The 42 STEP supplied with this set includes the matching cable, clip and original mounting pad.
"""
from pathlib import Path
import cadquery as cq
Z=(0,0,1)
def box(a,b,rd=0,ax='|Z'):
    x,y,z=[v-u for u,v in zip(a,b)]
    w=cq.Workplane().box(x,y,z,centered=False)
    if rd:w=w.edges(ax).fillet(rd)
    return w.val().translate(a)
def cyl(p,d,r,h):return cq.Solid.makeCylinder(r,h,p,d)
''' +s[s.index('def mount('):s.index('def final()')]+'''
if __name__=='__main__':
    d=Path(__file__).resolve().parent/'Rebuilt'
    d.mkdir(exist_ok=True)
    g=mount()
    b=g.BoundingBox()
    g=g.translate((-b.xmin,-b.ymin,-b.zmin))
    g.exportStl(str(d/'Rear cable clip.stl'),.008,.06,relative=False)
    cq.exporters.export(g,str(d/'Rear cable clip.step'))
'''
(dest/'Source/rear_clip.py').write_text(code)
p=dest/'Read me.md';s=p.read_text().replace('The command-line recheck of the exported projects','The command-line recheck of the exported projects')
s=s.replace('Reinforced** profile','Reinforced** profile')
if 'rear_clip.py' not in s:s+='\nThe matching cable cradle can be regenerated with **Source/rear_clip.py**. Use the supplied 42 STEP when updating the complete hose and umbilical.\n'
p.write_text(s)
p=root/'CPAP prototype/Read me.md'
s=p.read_text()
if 'four-wall lift in Main' not in s:
 t=s.split('\n',1)
 p.write_text(t[0]+'\n\n**For the four-wall lift in Main**, use the [offset rear clip and updated cable route](../Four-wall%20truss%20arms/Movement%20check.md). The straight clip in this historical V8 kit interferes with the installed rear arm.\n'+t[1])
p=root/'Read me.md'
s=p.read_text().replace('## DownDraft Bambu in Main · V11','## DownDraft Bambu in Main').replace('Saved V11 printer','V11 before the rear clip update')
if '## Installed lift and clearance' not in s:
 s=s.replace('## DownDraft Bambu in Main','''## Installed lift and clearance

[View the complete printer and move the bed](Four-wall%20truss%20arms/Bed%20travel.html) · [Read the travel limits](Four-wall%20truss%20arms/Movement%20check.md) · [Download the current four-wall package](R2%20four-wall%20truss%20arms%20-%20H2S.zip)

The four-wall holders, short caps, 70 mm guides and offset rear cable clip are in Main. At extreme lift and tilt the bed can reach the X beam or moving head. The warning in tab 20 refers to the parked beam.

## DownDraft Bambu in Main''',1)
p.write_text(s)
for q in [dest/'Read me.md',dest/'Movement check.md']:
 for txt in re.findall(r'\]\(([^)]+)\)',q.read_text()):
  if not txt.startswith('https'):assert (dest/unquote(txt)).exists(),txt
for p in dest.glob('*.3mf'):
 with zipfile.ZipFile(p)as z:
  c=json.loads(z.read('Metadata/project_settings.config'))
  print(p.name, c['layer_height'],c['wall_loops'],c['sparse_infill_density'],c['enable_support'],c['brim_width'])
  assert c['wall_loops']=='4' and c['sparse_infill_density']=='0%' and c['layer_height']=='0.2' and c['enable_support']=='0' and c['brim_width']=='4'
  assert b'modifier_part' not in z.read('Metadata/model_settings.config') and not z.testzip()
assert not any((root/n).exists()for n in names)
assert len(list(csv.reader(open(dest/'Bed travel.csv'))))==10802
assert (root/'20 R2 magnetic lift.step').read_bytes()==Path('20 R2 magnetic lift.step').read_bytes()
assert (dest/'42 CPAP - hose and umbilical.step').read_bytes()==Path('42 CPAP - hose and umbilical.step').read_bytes()
arc=root/'R2 four-wall truss arms - H2S.zip'
out=arc.with_suffix('.new.zip')
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(dest.rglob('*')):
  if p.is_file() and 'Rebuilt' not in p.parts and '__pycache__' not in p.parts:z.write(p,p.relative_to(dest))
with zipfile.ZipFile(out)as z:
 assert z.testzip()==None and all(z.read(n)==(dest/n).read_bytes()for n in z.namelist())
 print('checked',len(z.namelist()),'files,',out.stat().st_size)
out.replace(arc)
