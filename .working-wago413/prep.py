from pathlib import Path
from os import environ
P=Path('../.working-bed-frame')
s=(P/'project.py').read_text().replace('2020 bed stay and WAGO holder','3 x 221-413 carrier').replace('[(145,160),(210,160)]','[(170,160)]').replace("[out/'Bed cable stay.stl',out/'wago_221-412_mount.stl']","[out/'WAGO 3x 221-413.stl']").replace("'brim_width':'6'","'brim_width':'4'")
Path('project.py').write_text(s)
s=(P/'art.py').read_text().replace('from saved import flexref','from fit import *').replace('from package import *','from base import box')
Path('img.py').write_text(s)
s=(P/'moreart.py').read_text().replace('from art import *','from img import *').replace('H2S - T frame cable supports','H2S - WAGO 3x 221-413').replace('),380,sz,sz','),152,sz,sz')
Path('thumb.py').write_text(s)
s=(P/'studio.sh').read_text().replace('H2S - T frame cable supports','H2S - WAGO 3x 221-413')
s=s[:s.index('cp plate')]+'"$PY" thumb.py\n'+s[s.index('(cd check'):]
Path('studio.sh').write_text(s)
