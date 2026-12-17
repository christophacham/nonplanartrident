from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from shutil import copytree
from urllib.parse import unquote
import re
root=Path('../outputs/R2 250')
kit=Path('kit')
out=root/'Heat-set deck'
copytree(kit,out,dirs_exist_ok=True)
archive=root/'R2 heat-set deck - H2S.zip'
with ZipFile(archive,'w',ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(out.iterdir()):
  z.write(f,arcname=out.name+'/'+f.name)
with ZipFile(archive) as z:
 assert z.testzip() is None
 assert len(z.namelist())==len(list(kit.iterdir()))==15
 for f in kit.iterdir():
  assert f.read_bytes()==(out/f.name).read_bytes()==z.read(out.name+'/'+f.name)
print('ZIP verified',archive.resolve(),archive.stat().st_size)
readme=root/'Read me.md'
guide=readme.read_text()
section='''## Heat-set electronics deck in Main

[Main deck](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2efc08800fc2ecccfe8eed4b) · [V19 before the conversion](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/6cd5106938653a0b46ab490b/e/e1fc7d536dc0dd2fdafa8b66) · [Assembly guide](Heat-set%20deck/Read%20me.md) · [H2S projects, STLs and STEP](R2%20heat-set%20deck%20-%20H2S.zip)

All 12 panel joints use Ø5 × 4 mm Voron M3 inserts. If you have V19, keep 01 and 04 and [print 02 and 03 together](Heat-set%20deck/Reprint%20only%20-%2002%20and%2003.3mf). The [updated STEP](Heat-set%20deck/Heat-set%20deck%20-%20installed.step) supersedes the original 50 BLDC tie deck snapshot here.

'''
for folder,md in [(root,section),(out,(out/'Read me.md').read_text())]:
 for href in re.findall(r'\]\(([^)]+)\)',md):
  if not href.startswith('https:'):
   assert (folder/unquote(href)).is_file(),href
print('Local links verified')
marker='## Change the print colors'
assert marker in guide
if section not in guide:readme.write_text(guide.replace(marker,section+marker,1))
