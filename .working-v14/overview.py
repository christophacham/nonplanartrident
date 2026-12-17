from view import *
from pathlib import Path
# Upper rail underside with covers lifted away, and a front-side view of the deployed cartridge
see('run',combine(scope='run',mode='cut'),[1,-.24,-.76],[-382,201,-45],154,(1800,586),2)
see('glide',combine(0,scope='plug'),[.90,-1,.27],[-361,10,-88],105,(955,1140),2)
see('keyed',combine(scope='naked',mode='explode'),[1.18,-1,.49],[-350,8,-90],107,(1032,990),2)
see('installed',combine(scope='all',shift=[0,0,0]),[.52,-1,.39],[-197,159,-300],805,(888,1140),2)
