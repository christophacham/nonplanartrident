"""Bundle self-contained OpenFOAM meshes, settings, logs and a final saved field."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import os,sys
R=Path(__file__).resolve().parent
out=R.parents[1]/'outputs/R2 250/ALPS cooling'
def one(name):
 print('Packing',name,flush=True)
 case=R/name
 end=80 if name.startswith('Match') else 160
 assert 'End' in (case/'flow.log').read_text()[-100:]
 with ZipFile(R/(name+'-case.zip'),'w',compression=ZIP_DEFLATED,compresslevel=1) as z:
  for k in ['0','constant','system',str(end)]:
   for f in sorted((case/k).rglob('*')):
    if f.is_file() and f.name not in ['aerodata.npz','stats.txt']:
     z.write(f,f.relative_to(R))
  for fn in ['mesh.npz','index.npz','flow.log','check.log']:z.write(case/fn,Path(name)/fn)
  z.write(R/(name+'.log'),name+'/setup.log')
  for fn in ['analysis.py','analyze.py']:z.write(R/fn,fn)
  if name=='Manifold':
   z.writestr('fork_report.py',(R/'fork_report.py').read_text().replace('../../outputs/R2 250/ALPS cooling/Manifold.csv','Manifold.csv'))
   recipe='python fork_report.py'
  else:
   recipe='python analyze.py '+name
  z.writestr('Run instructions.md',f"""# {name} · HeatCore 4 cooling screen

This case is from OpenFOAM v1912 on Linux x86-64, with 32-bit labels and double precision. The mesh uses SI units. See the accompanying comparison notes for the limits of the model.

The original inlet settings, solution, and calculated fields at iteration {end} are included. To run from the saved initial state in a working copy, move the {end} directory outside the case. Run `checkMesh` and `simpleFoam` from the case directory. The existing `system/controlDict` starts at the latest available iteration.

From the directory above the case, use `{recipe}` with NumPy and SciPy to report predicted velocities and pressure. The fluid index arrays are necessary for this calculation. Positions in `mesh.npz` are in millimetres relative to the tip. The nonuniform hexahedral grid uses stepped walls. The paired branches use a level bed with 0.20 mm tip clearance. The isolated fork has no bed or nozzle.
""")
 with ZipFile(R/(name+'-case.zip')) as z:assert z.testzip() is None
if __name__=='__main__':
 for n in sys.argv[1:]:one(n)
