from model import *
from sceneP import wire,addSpring
import inspect
f,m,d=bodies()
head['striker']=mesh(d[0][1])
rows=[('fixed',n,g) for n,g in meshgroup(f).items()]+[('fixed',n,g.apply_translation(slide(13)))for n,g in meshgroup(m).items()]+[('fixed','spring',wire(addSpring(13)))]
src=inspect.getsource(parkcheck).replace('def parkcheck(i,m):','def env(i,m,base,span):').replace('np.array([-.5,-.15,0])','np.array(base)').replace('[250,250,0]','np.array(span)').replace('print(\'park\',i,sorted(rows)[:3]',"print('park',i,sorted(rows)[:8]")
exec(src)
env('outside X',rows,[18,-.15,0],[231.5,250,0])
env('outside Y',rows,[-.5,30,0],[18.5,219.85,0])
for x in [0,2,6,12,13]:
 for y in [21,25,28,30]:
  print(x,y,S.cm({n:g for t,n,g in rows}).in_collision_single(head['striker'],transform=T([x,y,0]),return_names=True))
