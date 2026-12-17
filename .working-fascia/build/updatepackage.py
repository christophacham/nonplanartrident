from pathlib import Path
import shutil,zipfile,io,trimesh as tr,json,os,re
out=Path('../../outputs/R2 250/Curved front')
stage=Path('fixpack')
for a,b in [('view','Installed'),('joint','Corner'),('face','Front')]:
 shutil.copyfile('../flush/final/fixed'+a+'.png',stage/(b+'.png'))
for name,target in [('FixedRoute.png','USB paths.png'),('FixedInside.png','USB guide.png')]:
 shutil.copyfile(name,stage/target)
for src in out.iterdir():
 if not (stage/src.name).exists():shutil.copyfile(src, stage/src.name)
rep=json.loads(Path('vf/result.json').read_text())
assert rep['return_code']==0
print(rep['sliced_plates'][0]['total_predication']/3600,rep['sliced_plates'][0]['filaments'])
s=(out/'Read me.md').read_text().replace('12 h 26 min | 293 g','12 h 19 min | 292 g')
if 'Closed ends' not in s:
 s=s.replace('## Parts to print','''## Closed ends

The inside wall now runs across the end of each grille. Both of the partial recesses and the through-opening are filled on each side. If you already printed the matching half-hex corners, keep them. Only the front carrier changed. The revised Onshape export measures 0.20 mm minimum clearance at each foot. The five-part Onshape interference check reported no overlap.

![Inside the right joint before and after closing the end](Inside%20corner.png)

## Parts to print''')
(stage/'Read me.md').write_text(s)
for src in stage.glob('*.stl'):
 m=tr.load(src);print(src.name, m.is_volume,round(m.volume,1));assert m.is_volume
 if src.name=='Front - one color.stl':assert abs(m.volume-198940)<12
for src in stage.glob('*.3mf'):
 with zipfile.ZipFile(src) as z:
  assert z.testzip() is None and not any(n.endswith('.gcode') for n in z.namelist())
assert {p.name for p in stage.iterdir()}=={p.name for p in out.iterdir()}|{'Inside corner.png'}
for link in re.findall(r'\]\(([^)]+)\)',s):
 if not link.startswith('https://'): assert (stage/link.replace('%20',' ')).exists()
fp=out.parent/'R2 curved front - H2S.zip'
with zipfile.ZipFile('corrected.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for src in sorted(stage.iterdir()):z.write(src,'R2 curved front/'+src.name)
with zipfile.ZipFile('corrected.zip') as z:print('Contents',len(z.namelist()));assert z.testzip() is None
for src in stage.iterdir():shutil.copyfile(src,out/src.name)
os.replace('corrected.zip',fp)
print(fp,fp.stat().st_size)
