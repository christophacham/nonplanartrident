from prepare import *
from shutil import copyfile
for i in range(1,5):copyfile(out/(names[i-1]+'.stl'), 'new%d.stl'%i)
raw=Path('fit.py').read_text()
from shapely import Polygon
exec(raw[raw.index('def strap()'):raw.index('panel=tr')].replace('22.)','13.)'))
local(strap().apply_translation([-203,276,-508])).export('demo.stl')
a=Path('../.working-deck-v19/preview.py').read_text()
a=a[:a.index('for k in [')].replace("old=place('prior2',dark2)","").replace('s.cycles.samples=7','s.cycles.samples=10')
a+="""
render('Overview',(0,0,.1),(.04,-.39,1),4.21,(1250,1180))
render('leftDetail',(1.47,-.37,.095),(.84,.38,.52),.301,(840,535))
render('midDetail',(.08,.81,.105),(-.89,.34,.5),.297,(840,535))
tie=place('demo',mat('Tie',(.04,.69,.53)))
render('demoDetail',(.08,.81,.113),(-.89,.34,.5),.297,(840,535))
"""
Path('shots.py').write_text(a)
