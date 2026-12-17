from model import *
from sceneP import wire,addSpring
import inspect
f,m,d=bodies()

rows=[('fixed',n,g) for n,g in meshgroup(f).items()]+[('fixed',n,g.apply_translation(slide(11)))for n,g in meshgroup(m).items()]+[('fixed','spring',wire(addSpring(11)))]
src=inspect.getsource(parkcheck).replace('def parkcheck(i,m):','def env(i,m,base,span):').replace('np.array([-.5,-.15,0])','np.array(base)').replace('[250,250,0]','np.array(span)').replace('print(\'park\',i,sorted(rows)[:3]',"print('park',i,sorted(rows)[:8]")
exec(src)
env('outside X',rows,[15,-.15,0],[234.5,250,0])
env('outside Y',rows,[-.5,24,0],[15.5,225.85,0])
