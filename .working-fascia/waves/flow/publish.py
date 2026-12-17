from pathlib import Path
import shutil,zipfile
root=Path('../../../outputs/R2 250')
pack=Path('pack')
dest=root/'Nonplanar ducts'
archive=root/'R2 Nonplanar ducts - H2S.zip'
shutil.copy2(archive,'Previous straight grooves.zip')
for f in dest.iterdir():
 assert (Path('../pack')/f.name).read_bytes()==f.read_bytes()
shutil.copy2(dest/'Voron LICENSE',pack/'Voron LICENSE')
txt=(dest/'Read me.md').read_text()
txt=txt[:txt.index('The four waves')]+'''The central Nonplanar mark is 37.8 mm wide. Each shoulder carries three longer versions of the same smooth wave, mirrored across the center. All ten grooves are 1 mm deep. The fan pockets, air passages and mounting points retain their geometry. The preview shades the grooves for clarity. Print the part in one color.

'''+txt[txt.index('![Recessed'):]
txt=txt.replace('change mark width or recess depth on both housings. Suppressing it restores the chevrons.', 'change the central mark width or the shared recess depth on both housings. Suppressing it restores the chevrons and straight grooves.').replace('23 h 22 min','23 h 21 min').replace('All four recesses remained separate on layers 198–202. Both Onshape solids have at least 2.5 mm of material behind the mark.', 'All ten recesses remained separate on layers 198–202. Both Onshape solids have at least 2.5 mm of material behind every recess. The minimum gap between the curved shoulder grooves is 2.61 mm.')
(pack/'Read me.md').write_text(txt)
with zipfile.ZipFile(pack/'H2S - Nonplanar duct.3mf') as a,zipfile.ZipFile('slice/studio.3mf') as b:
 assert a.testzip()==None and not any(k.endswith('.gcode') for k in a.namelist())
 assert all(a.read(k)==b.read(k) for k in b.namelist() if not k.endswith('.png'))
with zipfile.ZipFile('curved.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(pack.iterdir()):z.write(f,f.name)
with zipfile.ZipFile('curved.zip') as z:
 assert z.testzip()==None and len(z.namelist())==6
 for f in pack.iterdir():
  if f.name!='Voron LICENSE':shutil.copy2(f,dest/f.name)
shutil.copy2('curved.zip',archive)
with zipfile.ZipFile(archive) as z:
 assert all(z.read(f.name)==f.read_bytes()for f in dest.iterdir())
 print(z.namelist())
readme=root/'Read me.md'
orig=readme.read_text()
note=orig.replace('Use **Nonplanar ducts** for the four-wave version.', 'Use **Nonplanar ducts** for the center logo with three curved grooves on each shoulder.')
if note!=orig:readme.write_text(note)
