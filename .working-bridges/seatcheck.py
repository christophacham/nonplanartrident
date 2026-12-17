from prepare import *
import shapely as sh
from shapely.geometry import Point,LineString
t=(ref/'confirm.py').read_text()
exec(t[t.index('def layer('):t.index('def load(')])
o=tr.load('02.stl')
centers=[(-190.54,y) for y in [53,105,155,205,255,303]]+[(-251,319.5),(-290,319.5),(-328,319.5)]
for z in [-504.02,-505.5,-507.97,-508.97]:
 rings(o,z,centers,2.2)
print('All 9 pilots on 02 clear')
for name in ('D','E','B','C'):
 file=Path(Path('final'+name+'/filename.txt').read_text())
 with zipfile.ZipFile(file) as arch:
  assert not arch.testzip() and not any(n.endswith('.gcode') for n in arch.namelist())
  print(file.name, 'checked')
