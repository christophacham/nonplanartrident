from pathlib import Path
import subprocess,shutil,re,json,zipfile,trimesh as tr,os
from base64 import b64encode
out=Path('../../outputs/R2 250/Curved front')
stage=Path('rearpack')
prior=Path('openpack')
def card(path,images):
 data=['<svg width="1840" height="718" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"><rect width="1840" height="718" fill="#fff"/>']
 for idx,(file,title) in enumerate(images):
  raw=b64encode(Path(file+'.png').read_bytes()).decode()
  data.append(f'<g transform="translate({idx*928} 0)"><rect width="912" height="634" fill="#f5f7fa"/><image width="912" height="634" xlink:href="data:image/png;base64,{raw}"/><rect y="634" width="912" height="84" fill="#1d2227"/><rect x="28" y="659" width="5" height="34" fill="#fa343a"/><text x="51" y="688" font-family="Adwaita Sans" font-size="33" font-weight="bold" fill="white">{title}</text></g>')
 data.append('</svg>')
 subprocess.run(['rsvg-convert','-o',str(path)],input=''.join(data).encode(),check=True)
card(stage/'Print orientation.png',[('afterwing','Open divider'),('platefront','Rear face down on the H2S')])
card(stage/'Divider.png',[('beforewing','Previous divider'),('afterwing','Open cable route')])
for a,b in [('view','Installed'),('joint','Corner'),('face','Front')]:
 shutil.copyfile('../flush/final/backplate'+a+'.png',stage/(b+'.png'))
for name,target in [('routing','USB routing'),('backlive-3','USB guide'),('backlive-0','Open back'),('backlive-2','Underside'),('platefront','H2S plate')]:
 shutil.copyfile(name+'.png',stage/(target+'.png'))
for src in prior.iterdir():
 if src.name in ['Voron LICENSE','Inside corner.png','H2S - black corners.3mf'] or (src.suffix=='.stl' and src.name[0] in 'AB'):
  shutil.copyfile(src,stage/src.name)
rep=json.loads(Path('rearcheck/result.json').read_text())
p=rep['sliced_plates'][0]
assert rep['return_code']==0 and p['warning_message']=='' and p['times']['support_toolpath_time']==0
assert 'Support' not in p['feature_type_times']
print('slice',p['total_predication']/3600,sum(a['total_used_g'] for a in p['filaments']))
prev=(prior/'Read me.md').read_text()
s=prev.split('![Curved front')[0]+'''## Print the front with its rear face on the plate

Open the [H2S front project](H2S%20-%20curved%20front.3mf) and keep the supplied orientation. The flat rear rim goes down. The red line and honeycomb face up. The front prints as one piece. The matching half-hex corners, pads and hardware are unchanged.

![New opening behind the display and orientation on the H2S](Print%20orientation.png)

Both triangular dividers beside the screen are open. The inclined inner faces carry the curved wings during printing. Three openings under the 35° display give access to the Pi and fasteners. The angled ends of these openings leave 3 mm bridges at their tips. The outer ends of the grille remain closed.

[Before and after](Divider.png) · [Rear face](Open%20back.png) · [Underside](Underside.png) · [Installed front](Installed.png)

## Front print settings

The front project follows [Voron’s print settings](https://docs.vorondesign.com/sourcing.html#print-settings). It uses black and red ASA at 100% scale. See [Voron’s material guide](https://docs.vorondesign.com/materials.html).

| Setting | Front project |
| --- | --- |
| Printer | Bambu Lab H2S with 0.4 mm nozzle |
| Layer height | 0.20 mm including the first layer |
| Extrusion width | 0.40 mm, classic walls |
| Walls and solid layers | 4 walls, 5 top, 5 bottom |
| Infill | 40% gyroid |
| Generated supports | Off |
| Adhesion | 6 mm outer brim |
| Placement | Rear face down, rotated 42.5° across the bed |
| Print size | 279.8 × 264.1 × 93.0 mm before the brim |
| Two-color estimate | 10 h 37 min, 202 g including the color changes |

The H2S profile used for the check has a 340 × 320 mm printable area. The first layer including the brim fits. The project assigns black to filament 1 and red to filament 3. Check the mapping before slicing. The [one-color STL](Front%20-%20one%20color.stl) and [left fit section](Fit%20sample%20-%20left%20corner%20and%20USB%20fit.stl) are also oriented rear face down.

Bambu Studio 02.09.02.65 completed the final 464-layer slice with no floating-section warning and zero support toolpaths. An independent 0.2 mm section check found one connected footprint and no disconnected layer starts above 0.02 mm². The longest unsupported portion of an individual move marked as a bridge or overhang wall measured about 4.6 mm against the preceding CAD section. The remaining places to inspect are the screw openings and underside of the screen lip. These checks are digital. Print quality and physical fit have yet to be tested.

The command-line log flagged T65535 during the H2S profile’s final AMS unload. No machine G-code is included. Re-slice the project with your installed H2S profile and review the unload sequence.

## Installation

1. If you already have the matching black corner bodies, keep them. For a first build, [the original corner plate](H2S%20-%20black%20corners.3mf) contains B left and A right as viewed from the front. Its separate settings still use 22% infill and supports. Reuse the red pads, feet and hardware. The spare pad STLs are included.
2. Check the fit with the brim removed. Position the frame nuts 86 and 147 mm either side of centre. The corner frame screws sit at ±168 mm. The screen keeps its 103.7 × 51 mm hole pattern. All four frame screw paths and the four display driver paths cleared in CAD.
3. Seat the screen and Pi, plug in the four leads and lay them in from the rear. Let the bundle rest on the lower rail and secure it to the existing deck tie points. Leave slack for servicing and check the real bend radii and underside clearance. The colored paths below stop inside the bay.

![Open sides and four USB leads](USB%20routing.png)

[Close-up of the USB leads](USB%20guide.png) · [Corner fit](Corner.png)

'''+prev[prev.index('## CAD checks'):prev.index('[51A]')]+'''[51A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/ff88cafab2f14e5bfd1e9485) builds the final geometry. The functions rearFaceDown, rearSill and backReturn control the two openings and print surfaces. [51B](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/65c2e02e07e8b306e1d3f2ce) retains the imported base. Tab 52 contains the display and the cable reference models.

'''+prev[prev.index('The five-part STEP'):]
s=s.replace('The ends remain closed on both sides.','The outer corner joints remain closed.').replace('the original','the original')
(stage/'Read me.md').write_text(s)
assert len(list(stage.glob('*.stl')))==6 and len(list(stage.glob('*.3mf')))==2
for src in stage.glob('*.stl'):
 m=tr.load(src);print(src.name,m.is_volume,round(m.volume,1));assert m.is_volume and m.nondegenerate_faces().all() and m.unique_faces().all()
 if src.name=='Front - one color.stl':assert abs(m.volume-251145)<12 and abs(m.extents[2]-93.01)<.05
for src in stage.glob('*.3mf'):
 with zipfile.ZipFile(src) as z:
  assert z.testzip() is None and not any(n.endswith('.gcode') for n in z.namelist())
  if 'curved front' in src.name:
   opts=json.loads(z.read('Metadata/project_settings.config'))
   for k,v in dict(wall_loops='4',enable_support='0',wall_generator='classic',top_shell_layers='5',bottom_shell_layers='5',sparse_infill_density='40%',sparse_infill_pattern='gyroid',line_width='0.4',layer_height='0.2').items():assert opts[k]==v
for link in re.findall(r'\]\(([^)]+)\)',s):
 if not link.startswith('https://'): assert (stage/link.replace('%20',' ')).exists()
fp=out.parent/'R2 curved front - H2S.zip'
with zipfile.ZipFile('readyrear.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for src in sorted(stage.iterdir()):z.write(src,'R2 curved front/'+src.name)
with zipfile.ZipFile('readyrear.zip') as z: print('Contents',len(z.namelist()));assert z.testzip() is None
if fp.exists() and not Path('before-rear-down.zip').exists():shutil.copyfile(fp,'before-rear-down.zip')
for obsolete in ['USB paths.png','Fit sample - left corner and open USB.stl']:
 if (out/obsolete).exists():
  assert (out/obsolete).read_bytes()==(prior/obsolete).read_bytes()
  shutil.move(out/obsolete,Path('prior-'+obsolete))
for src in stage.iterdir():shutil.copyfile(src,out/src.name)
os.replace('readyrear.zip',fp)
index=out.parent/'Read me.md'
desc=index.read_text()
desc=desc.replace('The 51A Feature Studio opens the back for four USB leads, adds the accent and sets the frame and corner clearances.', 'Both screen dividers are open. The [front H2S project](Curved%20front/H2S%20-%20curved%20front.3mf) prints on the flat rear rim with supports off. The 51A Feature Studio sets the openings, accent and clearances.')
index.write_text(desc)
with zipfile.ZipFile(fp) as z:
 for f in stage.iterdir():assert f.read_bytes()==z.read('R2 curved front/'+f.name)==(out/f.name).read_bytes()
print(fp,fp.stat().st_size)
