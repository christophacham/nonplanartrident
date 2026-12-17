from info import *
from frame import fixed
from examine import getParts
k=sys.argv[1]
g=read(home/('side'+k))
new=getParts('36')
new['left']=(g.mirror('YZ'),'',1)
new['right']=(g,'',1)
new['bridge']=(read(home/'crown'),'',1)
for n,(a,col,loc) in getParts('43').items():
 if n.startswith('Cut end') or n.startswith('Toolhead'):new[n]=(a.translate(tuple(-origin)),col,1)
s=Path('screen.py').read_text()
s=s[s.index('d=fixed()'):].replace('[-125,125,-100,100,-75,75,-50,50,-25,25,0]:','np.linspace(-125,125,11)+2.549:',1).replace('[-125,125,-100,100,-75,75,-50,50,-25,25,0]:','np.linspace(-125,125,11):').replace('x-46,y+26,166','x-33.0896,y+49.9543,166').replace("out/'Rigid clearance screen.csv'","home/('Clearance'+k+'.csv')")
import csv
exec(s)
