from pathlib import Path
import os,csv,zipfile,json
from pypdf import PdfReader
from PIL import Image
import trimesh,numpy as np
p=Path(os.environ['FF']); d=p/'Analysis'
data=[json.loads(f.read_text()) for f in sorted(d.glob('*.json'))]
with open(d/'Fork comparison.csv','w',newline='')as f:
 w=csv.DictWriter(f,fieldnames=data[0].keys());w.writeheader();w.writerows(data)
for k in ['frontRev','frontW','rearFinal','rearDeep']:
 a=np.load(k+'-base-1.55.npz')
 np.savez_compressed(d/(k+'-base-1.55.npz'),**{x:np.asarray(a[x],dtype='float32' if a[x].dtype.kind=='f' else 'int32') for x in a.files})
read="""# Trident R2 250 · Tapered Z forks

[5B Working lift](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/c8aeb0b5a82be3805103456d) · [Print files](Parts/Joint) · [Fit guide, page 4](5E%20Y-frame%20-%20cut%20and%20layout%20guide.pdf) · [BOM](Frame%20and%20lift%20BOM.csv)

The three one-piece forks replace the stepped version. The front pair is mirrored. The rear uses a deeper section for the longer lever arm. The bearing carrier, rail stops, PHS6 joint, Ø6 shoulder, T8 mounting pattern, rod-end spacers and position of the bed are unchanged.

![Before and after](Views/Rear%20comparison.png)

## First fit

Use the right- and left-hand files for the corresponding sides of the printer. Print the rear first. The base of each STL is at Z = 0. Check slicer supports beneath both lugs and the rear pocket. Keep the Ø6.24 mm bore aligned through the two lugs. The opening remains 13 mm. The lug tips now have an 8.25 mm outer radius and a 0.32 mm pin-entry chamfer. Check the shoulder and nut seat fully before applying load.

The rear underside extends 5 mm farther down. A Ø24.4 mm recess preserves the original T8 seating plane. Clean support and check the insert tool can reach all four holes. The real flange must seat flat. Verify the rear body clears the actual Z drive, printed accessories and cable bundle at the bottom of travel. The three solids add approximately 54 g if printed solid in ASA, giving an estimated empty moving mass of 3.69 kg.

## Results and limits

The front fork deflected 0.198 mm compared with 0.259 mm previously. The rear deflected 0.463 mm compared with 0.742 mm. The [local finite-element comparison](Analysis/Fork%20comparison.csv) used the same idealised solid ASA model for both, with E = 1,600 MPa and Poisson ratio 0.36. A 100 N vertical load is shared by the lower halves of the pin bores. The vertical-guide mounting area is restrained horizontally. The nut seat is restrained vertically. Changing the mesh target from 2.1 to 1.55 mm changed peak movement by about 2% at the front and less than 1% at the rear. The front right is a mirror of the front left. The 5G Onshape simulation is the previous test of the unchanged aluminium carrier.

![Local rear fork analysis](Views/Fork%20displacement.png)

The plots show maximum local movement under load. The 99th percentile stress fell in both parts. Peak stresses near the restraints remain sensitive to the mesh. The model does not establish failure loads, heat resistance, fatigue or long-term creep. Support the plate independently during fitting. Check joint play, load and unload the fork in increments, and measure warm deflection and return error before relying on it for printing.

The [clearance sweep](CAD/End%20stop%20travel.csv) checked 10,801 poses at zero centre lift with one-degree increments through 30°. The 15 checked collision groups showed no intersections. The smallest nominal slider-to-stop gap was 1.85 mm. The separate [coarse distance check](Analysis/Coarse%20clearances.txt) samples the left and rear fork with four tilt settings and two-degree heading increments. These checks exclude full machine Z travel, flexible harness, build, nozzle and compliance.

## Using the package

The 5B STEP is the level input to the matching 5D pose script. The other complete STEP is fixed at 20°. The inputs in Analysis are for comparison only. The build parts are in Parts. In Analysis, frontW and rearFinal are the previous fork references, frontRev and rearDeep are the new designs. rearRev and rearHigh are intermediate variants. For the full model, the bed remains unchanged except for the forks. The standalone rail views do not contain the forks.

For the local test use Python, NumPy, SciPy, gmsh and pyamg. From a working directory run `python /path/to/Source/fea.py rearDeep 1.55` to reproduce the rear calculation. Mesh archives contain geometry, force, constraints, displacement and stress data. CAD regeneration uses the existing Hybrid V2, Hybrid V4 and Y-frame project source paths, their reference cache and the V4 CadQuery environment. Set WORK to the V2 geometry directory. Use export_forks.py files and export_forks.py model separately. Run scan.py 1 for the full sweep.
"""
(p/'Read me.md').write_text(read)
for v in (p/'Views').glob('*'):Image.open(v).verify()
assert len(PdfReader(next(p.glob('*.pdf'))).pages)==7
assert len(list(csv.DictReader((p/'CAD/Body groups.csv').open())))==250
a=list(csv.reader((p/'CAD/End stop travel.csv').open()))[1:]
assert len(a)==32403 and not any(sum(map(float,q[10:])) for q in a)
print('stop margin',min(float(q[5]) for q in a))
for n in ['Front left fork','Front right fork','Rear fork']:
 obj=trimesh.load_mesh(p/'Parts/Joint'/(n+'.stl'));print(n,obj.is_volume,obj.volume,obj.extents)
 assert obj.is_volume and obj.is_watertight
for only in [True,False]:
 files=sorted(p.rglob('*'))
 label='Tapered forks' if only else 'Y-frame fork revision'
 dest=p.parent/('R2 250 - '+label+'.zip')
 with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  for f in files:
   if not f.is_file()or '__pycache__' in str(f):continue
   if only:
    if f.parent==p/'Parts'/'Joint' and 'fork' in f.name:z.write(f,f.name)
    elif f.name in ['Rear comparison.png','Fork displacement.png']:z.write(f,f.name)
   else:z.write(f,f.relative_to(p.parent))
 with zipfile.ZipFile(dest)as z:
  assert z.testzip() is None
  print(dest,len(z.namelist()),dest.stat().st_size)
