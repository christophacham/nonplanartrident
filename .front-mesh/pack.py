from pathlib import Path
import shutil,zipfile,json,hashlib
from urllib.parse import unquote
import re
import trimesh as tm
out=Path('../outputs/R2 250')
d=out/'Front mesh option'
s=Path('kit')
zfile=out/'R2 51E front mesh - H2S.zip'
assert not d.exists() and not zfile.exists()
assert Path('classic2/front.3mf').read_bytes()==next(s.glob('*.3mf')).read_bytes()
p=json.loads(Path('classic2/result.json').read_text())['sliced_plates'][0]
assert p['warning_message']=='' and p['times']['support_toolpath_time']==0
assert tm.load(next(s.glob('*.stl'))).is_volume
assert Path('front.step').read_bytes()==next(s.glob('*.step')).read_bytes()
for name in re.findall(r'\]\(([^)]+)\)',(s/'Read me.md').read_text()):
 if not name.startswith('https'):assert (s/unquote(name)).exists()
shutil.copytree(s,d)
with zipfile.ZipFile(zfile,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(d.iterdir()): z.write(f,d.name+'/'+f.name)
with zipfile.ZipFile(zfile) as z:
 assert z.testzip() is None
 for f in sorted(d.iterdir()):assert z.read(d.name+'/'+f.name)==f.read_bytes()
print(d.resolve(),zfile.resolve(),zfile.stat().st_size)
