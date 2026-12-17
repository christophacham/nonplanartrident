from pathlib import Path
import shutil,zipfile,json,csv,numpy as np,re
d=Path('kitM');root=Path('../../outputs/R2 250')
dst=root/'Four-wall truss arms'
dst.mkdir(exist_ok=True)
archive=root/'R2 four-wall truss arms - H2S.zip'
def data(n,k,h,p):
 q=np.load(f'energy{n}{k}_{h}_{p}.npz')
 return np.r_[q['scores'],q['stress']]
with open(d/'Sensitivity.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['Mount','Mesh target mm','Density exponent','Comparison','Level flex','Vertical inward +28','Vertical outward -11','Side +28','Opposed +28','P99.5 level','P99.5 vertical inward','P99.5 vertical outward','P99.5 side','P99.5 opposed'])
 for k in [0,2]:
  for h,p,ver in [(1.9,1.5,'V'),(1.55,1.5,'V'),(1.9,1.2,'V'),(1.9,1.9,'V'),(1.9,1.5,'V_P')]:
   ratio=data('M_pkg',k,h,p)/data(ver,k,h,p)
   w.writerow(['Front' if k==0 else 'Rear',h,p,'Previous 4/0' if ver=='V' else 'Previous Reinforced',*np.round(ratio,5)])
g=d/'Read me.md';s=g.read_text().replace('This is a constrained search, not proof of a global optimum.','The search ranks the tested layouts only.').replace('The final geometry passed', 'The [mesh and material sensitivity checks](Sensitivity.csv) use 1.0 for each comparison design. With a finer 1.55 mm mesh the inward vertical flex of the final arm was 41% of the same-setting control in front and 38% in back. Changing the density exponent to 1.2 and 1.9 gave 40–43% in front and 37–41% in back. All of these checks are estimates.\n\nThe final geometry passed').replace('The front ends now print','The front arms now print').replace('It constrained the carriage pad and the flange vertically at the nut.','It fixed the carriage pad in three directions and constrained the nut flange vertically.')
g.write_text(s)
for p in d.rglob('*'):
 if not p.is_file() or 'Rebuilt' in p.parts:continue
 if p.suffix=='.3mf':
  with zipfile.ZipFile(p) as z:
   assert z.testzip()==None and not any(k.endswith('.gcode') for k in z.namelist())
   conf=z.read('Metadata/model_settings.config')
   assert b'modifier_part' not in conf and b'key="wall_loops"' not in conf
   m=json.loads(z.read('Metadata/project_settings.config'))
   expect={'layer_height':'0.2','sparse_infill_density':'0%','wall_loops':'4','inner_wall_line_width':'0.4','outer_wall_line_width':'0.4','bottom_shell_layers':'5','top_shell_layers':'5','enable_support':'0','printer_model':'Bambu Lab H2S'}
   assert all(m[k]==v for k,v in expect.items()),str(p)
   print(p.name,'verified')
 out=dst/p.relative_to(d);out.parent.mkdir(exist_ok=True);shutil.copy2(p,out)
for p in (dst/'Read me.md',):
 for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if not link.startswith('https'):assert (dst/link.replace('%20',' ')).exists(),link
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(dst.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(dst))
with zipfile.ZipFile(archive) as z:
 assert not z.testzip()
 assert all(z.read(n)==(dst/n).read_bytes() for n in z.namelist())
 print(len(z.namelist()),archive.resolve(),archive.stat().st_size)
 print(z.namelist())
ref=root/'Read me.md'
s=ref.read_text(); key='## New lift hardware\n'
if key in s and 'Four-wall%20truss%20arms' not in s:
 s=s.replace(key,key+'''
[Four-wall arm study and print guide](Four-wall%20truss%20arms/Read%20me.md) · [Inspect the final geometry and layers](Four-wall%20truss%20arms/Inspect%20arms.html) · [H2S plates, CAD and analysis](R2%20four-wall%20truss%20arms%20-%20H2S.zip)

For the uniform four-wall prototype use **Four-wall truss arms**. All three plates use 0.20 mm layers and 0% sparse infill with no local modifiers. These arms use 70 mm guide rods. Main in Onshape retains the installed lift.
''',1).replace('Use the Reinforced H2S project first.','The older Reinforced H2S project uses local wall modifiers.')
 ref.write_text(s)
