from pathlib import Path
import zipfile,shutil,re,json,os,trimesh as tm
from urllib.parse import unquote
out=Path('../outputs/R2 250')
kit=Path('kit')
dest=out/'Front mesh option'
src=Path('../.front-mesh/kit')
f=out/'R2 51E front mesh - H2S.zip'
assert zipfile.ZipFile(f).testzip() is None
for p in src.iterdir():
 assert p.read_bytes()==(dest/p.name).read_bytes()
for name in ['Original.png','Voron LICENSE']:shutil.copy2(src/name,kit/name)
shutil.copy2('bottom1.png',kit/'Detail.png')
shutil.copy2('front.step',kit/'51E Curved front - mesh option.step')
project=kit/'H2S - Front mesh and red accent.3mf'
(kit/'H2S - curved front.3mf').rename(project)
s=(src/'Read me.md').read_text()
s=s.replace('51E curved front with mesh','51E mesh front for the 5-inch Touch Display 2')
s=s.replace('Suppress **R2 front mesh - 6.25 mm 1** to see the original in that tab. Edit the feature to open the left or right side individually.', 'The last feature adjusts the screen fit. Suppress just **R2 Touch Display 2 - 5 inch fit 1** to compare the old bezel. Edit **R2 front mesh - 6.25 mm 1** to open the left or right side individually.')
s=s.replace('## What changes','''## Display fit

The [glass in tab 52](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/d4ec93d0a7e0996234254813) matches the [Raspberry Pi Touch Display 2 mechanical drawing, page 4](https://pip-assets.raspberrypi.com/categories/1083-raspberry-pi-touch-display-2/documents/RP-009106-MM-8-touch-display-2-product-brief.pdf#page=4). The 5-inch display is mounted in landscape at 35°. The 103.7 × 51 mm screw pattern is unchanged.

| Dimension | Nominal value |
| --- | --- |
| Glass | 143.40 × 91.46 × 0.70 mm, R5 corners |
| Opening | 144.60 × 92.66 mm, R5.60 corners |
| Edge clearance | 0.60 mm per side |
| Distance behind glass to recessed black ledge | 0.25 mm |

The former top rail came within roughly 0.15 mm of the lens. The revised black ledge blocks the view into the bay through the seam and leaves the glass unloaded at nominal dimensions. Center the screen on its four mounting points. If the glass catches the rim, stop before tightening the screws.

[Installed preview](Installed.png) · [View perpendicular to the glass](Display.png) · [Corner detail](Detail.png)

### Quick fit test

Print [the optional 3 mm thick ring](5%20inch%20display%20-%20fit%20ring.stl) flat as supplied with the larger opening facing up. Use the same material and scaling as the front and let the ring cool. Insert the bare display gently, with the electronics passing through the center. The glass should enter the recess freely. The ring checks the outline only. It does not reproduce the four mounting posts or the shrinkage of the full curved print.

The 51E **Clearance per edge** control adjusts the recess and corner radius together. The included files use 0.60 mm. Re-export the front if you change this value.

## What changes''')
s=s.replace('![Left wing and screw column](Detail.png)','![Lower corner of the revised bezel](Detail.png)').replace('10 h 50 min and 193.5 g','10 h 47 min and 191.8 g')
s=s.split('## Digital checks')[0]+'''## Digital checks

I measured the 51E and 52 Onshape exports at 740 points around the lens at four depths. The sampled radial gap was 0.599 to 0.600 mm. The closest glass-to-ledge distance was 0.250 mm. The four M2.5 screw and driver paths cleared in CAD. The rear display bracket retains its original seating contact. The nearest front corner gap was 0.20 mm. The mesh and USB tie paths retain the previous geometry.

The STEP file reopened as one valid solid. The two-color project uses the local solid and the original red accent. The local mesh and Onshape export differed by less than 0.04 mm at 20,000 sampled points in each direction. This is a check of the tessellations. Printed fit, shrinkage, strength and airflow have not been physically tested.

Adapted from the project’s Voron Trident R2 models. See the included Voron license.
'''
(kit/'Read me.md').write_text(s)
for name in re.findall(r'\]\(([^)]+)\)',s):
 if not name.startswith('https'):assert (kit/unquote(name)).exists()
for m in kit.glob('*.stl'):
 t=tm.load(m);assert t.is_volume and t.body_count==1
with zipfile.ZipFile(project) as z:
 assert not z.testzip() and not any(n.endswith('.gcode') for n in z.namelist())
 assert not any(b'M1006' in z.read(n) for n in z.namelist())
 print(json.loads(z.read('Metadata/project_settings.config'))['bridge_angle'])
assert 'PASS' in Path('live.log').read_text()
assert 'STEP True 1 1' in Path('through.log').read_text()
assert not json.loads(Path('rimcheck/result.json').read_text())['sliced_plates'][0]['warning_message']
with zipfile.ZipFile('updated.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(kit.iterdir()):z.write(p,dest.name+'/'+p.name)
with zipfile.ZipFile('updated.zip') as z:
 assert z.testzip() is None
 for p in kit.iterdir():assert z.read(dest.name+'/'+p.name)==p.read_bytes()
for p in kit.iterdir():
 if (dest/p.name).exists():assert (src/p.name).exists()
shutil.copy2(f,'prior_51E.zip')
for p in kit.iterdir():shutil.copy2(p,dest/p.name)
os.replace('updated.zip',f)
with zipfile.ZipFile(f) as z:
 for p in dest.iterdir():assert z.read(dest.name+'/'+p.name)==p.read_bytes()
print(dest.resolve(),f.resolve(),f.stat().st_size,'OK')
