from pathlib import Path
import re,os,shutil,zipfile,json,trimesh as tr
from urllib.parse import unquote
p=Path('Direct')
root=Path('../../outputs/R2 250')
folder=root/'Direct fan skirts'
folder.mkdir(exist_ok=True)
for a,b in [('final/integralfront','Front and intake'),('final/integralside','Rear and intake'),('final/integralskirt','Direct mount'),('final/integralclose','Bolt detail'),('stackD3v0','Right assembly'),('stackD2v0','Left assembly')]:
 shutil.copyfile(a+'.png',p/(b+'.png'))
shutil.copyfile(root/'Source/Voron LICENSE',p/'Voron LICENSE')
url='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/'
guide=f'''# Trident R2 250 · Direct fan mounts

[Onshape assembly]({url}e1fc7d536dc0dd2fdafa8b66) · [51 Skirts]({url}372e940e246e6f68dff38405) · [53 Fans and hardware]({url}2af9d1fde7245b2a020db14b) · [Installed STEP](Integral%20skirts%20-%20installed.step)

![Right intake with the fine mesh printed into its grille](Direct%20mount.png)

**Each grille prints in one piece.** The left skirt, right skirt, rear skirt and two 1 mm right fan spacers make five printed pieces. The previous set used fifteen across these same positions. The six clamps and four loose screens have been removed. Reuse the matching corner bodies, red accents and curved display front. The existing rear connector positions and cable routes remain unchanged.

## Print on the H2S

| Project | Contents | Estimated time | ASA |
| --- | --- | ---: | ---: |
| [01 Left](01%20-%20Left.3mf) | Exhaust skirt | 4 h 27 min | 90 g |
| [02 Right](02%20-%20Right.3mf) | Intake skirt and two 1 mm clearance frames | 4 h 35 min | 92 g |
| [03 Rear](03%20-%20Rear.3mf) | Rear skirt with both mesh vents | 5 h 20 min | 107 g |

Keep the supplied diagonal orientations. The flat inner faces and the fine mesh touch the bed. Each grille is 20 mm high in print orientation. The 0.8 mm mesh spans the first four 0.2 mm layers and uses a 6.25 mm pitch with nominal 0.75 mm webs. The grilles use black ASA, a 0.4 mm nozzle, Arachne walls, four perimeters, five solid layers at each surface, 40% gyroid and a 4 mm brim. All three projects sliced with zero support toolpaths and no floating-section warnings. The separate spacer STL is available for replacement. Its two copies are already on plate 02.

The Bambu Studio 02.09.02.65 command-line processor logged T65535 in the H2S profile’s final AMS filament unload. The editable projects contain no machine G-code. Re-slice with your installed profile and review the first four mesh layers and unload sequence.

## Fan installation

Viewed from the front of the printer, both right fans blow into the bay across the controller and both left fans blow out past the power supplies. Follow the airflow arrows on your actual fans. Keep their original cable exits clear.

![Assembly comparison with parts separated for clarity](Right%20mount%20comparison.png)

Use **16 black M3 × 6 socket-head screws**, four per fan, with the inserts already fitted to your 6020 fans. The skirts have clearance holes and recessed head seats. All screws go in from the exterior. The fan hole pattern is 50 × 50 mm.

- **Left exhaust** — Seat each fan directly against the skirt. The 2.4 mm printed shoulder leaves 3.6 mm of nominal screw reach.
- **Right intake** — Place one 1 mm spacer between each fan and the skirt. The 1.8 mm shoulder plus the spacer leave 3.2 mm of nominal reach. The existing right spacers can be reused. Their lighter color in the exploded image is for visibility.

[Left assembly](Left%20assembly.png) · [Right assembly](Right%20assembly.png) · [Recess detail](Bolt%20detail.png)

Start each screw by hand and check usable thread depth before tightening. The CAD fan bores are clearance references. The brass inserts and their internal threads are represented by your actual hardware. With power off, check that the rotors turn freely after tightening. The modeled right rotor sweep has 1 mm axial clearance to the grille and about 1.3 mm radial clearance to the frame. Check airflow, noise and electronics temperatures on the physical build. Replacing a damaged mesh now requires reprinting its skirt.

## CAD and verification

The live Onshape check covered the deck, skirt group, all four fan housings and rotors, the two right frames and sixteen fasteners. It found no interference in this selection. The three grille STLs came from the live export. Each has one watertight body and a connected first layer. The STEP contains five valid locally rebuilt solids in assembly position. The Onshape features are **R2 direct fan mounts - outside M3**, **R2 integral mesh - sides and rear** and **R2 side fan hardware - M3 x 6** in [51A]({url}ff88cafab2f14e5bfd1e9485). The front and matched rear corners remain separate.

![Rear grille retaining the original switch and power connector](Rear%20and%20intake.png)

Adapted from the project’s Voron Trident R2 models. See the included Voron license.
'''
(p/'Read me.md').write_text(guide)
for link in re.findall(r'\]\(([^)]+)\)',guide):
 if not link.startswith('https://'):assert (p/unquote(link)).exists(),link
for f in p.glob('*.stl'):
 m=tr.load(f);assert m.is_volume and m.unique_faces().all() and m.nondegenerate_faces().all() and abs(m.bounds[0,2])<.001,f
assert len(list(p.glob('*.3mf')))==3
for i,d in enumerate(['DDplateLeft','directvar1Right','DDplateRear'],1):
 d=Path(d)
 r=json.loads((d/'result.json').read_text())
 assert r['return_code']==0 and not r['sliced_plates'][0]['warning_message'] and r['sliced_plates'][0]['times']['support_toolpath_time']==0
 f=next(p.glob(f'0{i} - *.3mf'))
 with zipfile.ZipFile(f) as z:
  assert z.testzip()==None and not any(n.endswith('.gcode') for n in z.namelist())
  cfg=json.loads(z.read('Metadata/project_settings.config'))
  print(f, cfg['enable_support'],cfg['wall_generator'],cfg['sparse_infill_density'],cfg['brim_width'])
assert len([l for l in Path('directstep.log').read_text().splitlines() if l.startswith('True')])==5
with zipfile.ZipFile('directkit.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(p.iterdir()):z.write(f,'Direct fan skirts/'+f.name)
for f in p.iterdir():shutil.copyfile(f,folder/f.name)
name=root/'R2 direct fan skirts - H2S.zip'
os.replace('directkit.zip',name)
with zipfile.ZipFile(name) as z:
 assert z.testzip() is None
 for f in p.iterdir():assert z.read('Direct fan skirts/'+f.name)==(folder/f.name).read_bytes()
 print(name,name.stat().st_size,len(z.namelist()))
idx=root/'Read me.md'
txt=idx.read_text()
a=txt.find('## Matched rear corners and concealed fan mounts')
b=txt.find('## Change the print colors',a)
if a>=0 and b>a:
 txt=txt[:a]+'''## Matched corners, integral grilles and direct fan screws

[Current printing and assembly notes](Direct%20fan%20skirts/Read%20me.md) · [H2S plates, STLs and STEP](R2%20direct%20fan%20skirts%20-%20H2S.zip)

The mesh is integrated into the two side skirts and rear skirt. Fit four black M3 × 6 screws from the outside into each fan. Use one 1 mm spacer per right intake fan. The two left exhaust fans mount directly. Keep the curved front and the matching half-hex corner pairs. For a first build, the [corner plate](Curved%20front/H2S%20-%20black%20corners.3mf) prints one pair. The second pair rotates 180° for the rear.

The [clamp version](Matched%20skirts/Read%20me.md) and [earlier flush-pad version](Flat%20side%20skirts/Read%20me.md) are historical references.

'''+txt[b:]
 idx.write_text(txt)
