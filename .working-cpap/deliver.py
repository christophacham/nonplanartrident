from setup import *
from parts import *
import shutil,csv,json,zipfile,os
from pathlib import Path
import numpy as np
folder=out/'Simulation'
for name in ['05 Cut end - 9 mm grip boot','10 Rear cable keeper']:
 k='Cut end - 9 mm grip boot' if name.startswith('05') else 'Rear cable keeper'
 if name.startswith('10'):continue
 g=read('P'+k)
 m=mesh(g); v=np.array([-np.cos(np.deg2rad(44)),np.sin(np.deg2rad(44)),0])
 m.apply_transform(tm.geometry.align_vectors(v,[0,0,1]))
 m.apply_translation(-m.bounds[0])
 m.export(out/'Fit parts'/'Cut-end boot - flexible mockup.stl')
for f in (out/'Fit parts').glob('*.stl'):
 m=tm.load(f)
 print(f.name,m.is_volume,m.body_count)
 assert m.is_volume and m.body_count==1
v=out/'Hose travel.csv'
with open(v) as fp: rows=list(csv.DictReader(fp));assert len(rows)==121 and not any(r['Contact'] for r in rows)
with open(out/'Cable travel.csv') as fp: rows=list(csv.DictReader(fp));assert len(rows)==121 and not any(r['Contact'] for r in rows)
presets=['0','1']
# The shaping scripts need only the input dimensions or supplied STEP references.
src=out/'CAD source';src.mkdir(exist_ok=True)
for n in ['parts','fork','support','route','board','corrugate','lower','lo2','mellow','writeback','examine','kit','export','setup']:
 shutil.copy(n+'.py',src/(n+'.py'))
for n in ['motion496.npz','bundled.npz','self.log','gap2.log','caps.log','fit2.log','prec.log','sweep.log','fr3.log','wb.log','wire3.log']:
 shutil.copy(n,folder/n)
for n in ['reach3.py','many3.py','wire3.py','cable.py','wire.py','evaluate.py','frame.py','finalsweep.py','screen.py','wirecheck.py','self.py','viewer.py','motion.html','bound.npy','hose.npy','wires.npz','finalwire.npz']:
 shutil.copy(n,src/n)
for n in ['sht217','sht333','sht48','sht65','sht83','sht206','sht264','sht375']:
 shutil.copy(n+'.brep',src/(n+'.brep'))
# Assemble the input files for independent modeling without the original cache.
for n in ['35','36','37','43','42old']:
 shutil.copy('parts'+n+'.txt',src/('parts'+n+'.txt'))
shutil.copy('ribs3.brep',src/'ribs3.brep')
c=(src/'setup.py').read_text()
c=c.replace("out=root/'outputs/R2 250/CPAP prototype'","out=root/'Regenerated'\nout.mkdir(exist_ok=True)")
(src/'setup.py').write_text(c)
s=(src/'writeback.py').read_text()
(src/'writeback.py').write_text(s)
(src/'rebuild.sh').write_text('''#!/bin/bash
set -e
cd "$(dirname "$0")"
python parts.py
python board.py
python support.py
python route.py
cp parts42.txt parts42old.txt
python mellow.py
python export.py head
python writeback.py
python kit.py
''')
# Preserve the verified hose BREP. Generate the alternative with canonical circular arcs, never a failed trial.
p=src/'corrugate.py';p.write_text(p.read_text().split("if __name__")[0])
p=src/'lower.py';p.write_text(p.read_text().split("if __name__")[0])
p=src/'lo2.py';s=p.read_text().replace('a,b=biarc(h[-1])',"save(rib(h[:-1]),'ribs_upper')\na,b=biarc(h[-1])");p.write_text(s)
shutil.copy('cfd/data.py',folder/'data.py')
# Ship initial fields, mesh inputs, scripts and the data used in the graphics.
for n in ['Q60','M110','Q160','Q110']:
 src0=Path('cfd')/n
 p=folder/'runs'/n
 p.mkdir(exist_ok=True,parents=True)
 shutil.copy(src0/'mesh.npz',p/'mesh.npz')
 for file in ['U','p','phi']:
  shutil.copy(src0/'210'/file,p/file)
for n in ['Q60','M110','Q160','Q110','smooth110','w60','w110','w160','rib110','finepipe']:
 sub=folder/'runs'/n
 for d in ('0','system'):
  shutil.copytree(Path('cfd')/n/d,sub/d,dirs_exist_ok=True)
 for file in ('transportProperties','turbulenceProperties'):
  shutil.copy(Path('cfd')/n/'constant'/file,sub/file)
 if n not in ['Q60','M110','Q160','Q110']:
  shutil.copy(Path('cfd')/n/'data.npz',sub/'data.npz')
  for file in ('p','U','phi'):shutil.copy(Path('cfd')/n/('420' if n=='finepipe' else '600')/file,sub/file)
print('done')
