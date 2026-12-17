from pathlib import Path
import zipfile
P=Path('../../outputs/R2 250/ALPS industrial')
with zipfile.ZipFile(P/'OpenFOAM - cross slope and controls.zip','w',zipfile.ZIP_DEFLATED,compresslevel=1)as z:
 for name in ['TiltF','TiltV9','TiltJ','RefF','RefV9']:
  p=Path(name)
  assert 'Mesh OK' in (p/'check.log').read_text()
  assert 'End' in (p/'flow.log').read_text()[-100:]
  for sub in ['constant','0','160','system']:
   for f in sorted((p/sub).rglob('*')):
    if f.is_file():z.write(f)
  for n in ['mesh.npz','index.npz','check.log','flow.log']:z.write(p/n)
  z.write(name+'.log',name+'/summary.log')
 for f in ['analysis.py','analyze.py','stencil.py','generator.py']:z.write(f)
 z.writestr('readtilt.py',Path('readtilt.py').read_text().replace('../../outputs/R2 250/ALPS industrial/Sloped surface','Results'))
 z.writestr('Read me.md','''# OpenFOAM v1912 · F, J and V9

Open each named case in its own directory on Linux, with double precision and 32-bit labels. All cases include the original mesh, iteration zero and the final field. To run from scratch, move 160 out of a working copy of each case. Run checkMesh and simpleFoam in that copy. To recreate the final plot with the included fields, run python readtilt.py in the folder containing all five cases with numpy, scipy and matplotlib installed. The generator is a record of the original project geometry dependencies. The provided meshes make regeneration optional. Tilt cases have an uphill +X slope of 20 degrees. The Ref cases are level on the comparison grid. All have a 0.20 mm vertical tip gap and nominal 110 L/min at the branches. Only the final field is packaged. The full checkpoint table is in the project report.
''')
with zipfile.ZipFile(P/'OpenFOAM - cross slope and controls.zip')as z: print('Archive verification',z.testzip(),len(z.namelist()))
