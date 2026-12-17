from body2 import *
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
def testlip(k):
 g=read(home/('rough'+k));a=read(home/('pass'+k))
 q=a.cut(g,tol=1.e-5).Solids()
 for j in q:print('breakout',k,j.Volume(),bounds(j),flush=True)
 g=read(home/('mark'+k))
 print('joint volume',g.intersect(read(home/'crown')).Volume(),flush=True)
for n in sys.argv[1:]:testlip(n)
