from pathlib import Path
import shutil,zipfile,hashlib
root=Path('../../outputs/R2 250')
pack=Path('pack')
shutil.copy2(root/'Source/Voron LICENSE',pack/'Voron LICENSE')
f=root/'Nonplanar ducts'
assert not f.exists()
shutil.copytree(pack,f)
with zipfile.ZipFile(f/'H2S - Nonplanar duct.3mf') as a,zipfile.ZipFile('slice/studio.3mf') as b:
 assert a.testzip()==None
 assert not any(k.endswith('.gcode') for k in a.namelist())
 assert all(a.read(k)==b.read(k) for k in b.namelist() if not k.endswith('.png'))
name=root/'R2 Nonplanar ducts - H2S.zip'
with zipfile.ZipFile(name,'x',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(f.iterdir()):z.write(p,p.name)
with zipfile.ZipFile(name) as z:
 assert not z.testzip()
 print(name,z.namelist())
ref=root/'Read me.md'
orig=ref.read_text()
section='''## Nonplanar side ducts

[Current H2S project and CAD](R2%20Nonplanar%20ducts%20-%20H2S.zip) · [Print notes](Nonplanar%20ducts/Read%20me.md) · [Edit the pair in Onshape](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/32df787d6a5d08deab38a233)

Use **Nonplanar ducts** for the four-wave version. Print the same part twice. **R2 Nonplanar duct waves 1** changes both sides together. The original fit pack and root-level duct files retain the earlier chevrons.

'''
assert orig.count('## Flat side skirts')==1 and '## Nonplanar side ducts' not in orig
ref.write_text(orig.replace('## Flat side skirts',section+'## Flat side skirts'))
