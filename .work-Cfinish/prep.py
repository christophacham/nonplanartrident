from pathlib import Path
from shutil import copy2
d=Path('../outputs/R2 250')
src=d/'Crossbow C unified'/'Source'
for n in 'prod.py release.py build.py clips.py station.py route.py v14.py'.split():copy2(n,src/n)
fs='36A Cutter travel.fs';s=(d/'Printed Crossbow C'/'Source'/fs).read_text()
for old,new in [('-363.242,25.81,-100.098','-363.851,25.81,-100.063'),('-361.841,18.35,-89.911','-361.863,18.05,-89.858')]:
 a='nearDock(mid,'+old+')'
 assert s.count(a)==1
 s=s.replace(a,'nearDock(mid,'+new+') || '+a)
(src/fs).write_text(s)
Path('fs').mkdir(exist_ok=True)
Path('fs/current.txt').write_text(s)
print(len(s),s[:29],s[-50:])
