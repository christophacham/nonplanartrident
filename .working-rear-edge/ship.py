from pathlib import Path
import os,shutil,zipfile,hashlib
r=Path(os.environ['R']);o=Path(os.environ['O']);p=Path('Direct')
z=r/'R2 direct fan skirts - H2S.zip'
if not Path('previous.zip').exists():shutil.copy2(z,'previous.zip')
for name in ['03 - Rear.3mf','Rear skirt.stl']:shutil.copy2('fine/Direct/'+name,p/name)
for src,dst in [('finishedside.png','Rear and intake.png'),('finishedrear.png','Rear elevation.png'),('rear.step','Rear skirt.step')]:shutil.copy2(src,p/dst)
guide=(o/'Read me.md').read_text()
note='''## Continuous rear honeycomb

The raised divider used to split the last cell on the rear grille. The two end pockets now follow the adjacent rounded honeycomb and leave 4 mm of backing. The small returns at the top and bottom meet the existing ribs. The corner bodies, foot accents, mounting axes, mesh and power openings keep their original positions. **Only the rear skirt changes.**

![Before and after](Rear%20edge%20comparison.png)

[Rear STL in print orientation](Rear%20skirt.stl) · [Rear STEP in assembly position](Rear%20skirt.step) · [Rear elevation](Rear%20elevation.png) · [51D Feature Studio](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/72726e8e410e046082c8e999)

In tab 51, suppress **R2 rear grille - continuous hexagons 1** to compare the original. Leave **Blend rib ends** selected for the printed design. The 12 bodies remain separate. The closest modeled gap to each rear corner is 0.20 mm. Check the fit of the real parts before assembly. The IEC body has surface contact with the panel. The knurled insert references retain their original interference in the plastic.

'''
if '## Continuous rear honeycomb' not in guide:guide=guide.replace('## Print on the H2S',note+'## Print on the H2S')
guide=guide.replace('5 h 20 min | 107 g','5 h 09 min | 105.5 g').replace('The three grille STLs came from the live export.', 'The left and right grille STLs came from the live export. The revised rear STL and STEP use the local CAD model. The removed volumes from Onshape and local CAD were 4.739 and 4.733 cm³, respectively.').replace('The editable projects contain no machine G-code.', 'The editable projects contain no sliced toolpaths. The revised rear project omits printer start and end tones.').replace('The live Onshape check covered','The original live Onshape check covered')
(p/'Read me.md').write_text(guide)
for f in p.iterdir():shutil.copy2(f,o/f.name)
with zipfile.ZipFile('ready.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as a:
 for f in sorted(o.iterdir()):
  if f.is_file():a.write(f,f.relative_to(r))
with zipfile.ZipFile('ready.zip')as a:
 assert not a.testzip()
 for f in p.iterdir():assert a.read(str(f.relative_to(p.parent)).replace('Direct/','Direct fan skirts/'))==f.read_bytes()
 print('checked',len(a.namelist()),'files')
os.replace('ready.zip',z)
p=r/'Read me.md'
s=p.read_text()
key='[Current printing and assembly notes](Direct%20fan%20skirts/Read%20me.md) · [H2S plates, STLs and STEP](R2%20direct%20fan%20skirts%20-%20H2S.zip)'
if key in s and 'Rear%20edge%20comparison' not in s:p.write_text(s.replace(key,key+'\n\n[Rear grille edge comparison](Direct%20fan%20skirts/Rear%20edge%20comparison.png) · [Replacement rear STL](Direct%20fan%20skirts/Rear%20skirt.stl) · [Rear H2S plate](Direct%20fan%20skirts/03%20-%20Rear.3mf). The end hexagons now meet the outer rim without the raised divider. Both existing corners still fit in CAD.'))
