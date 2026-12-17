from route import *
import time
h,c=paths();h=[line(p0-9*u,p0)]+h
def rib(path,dt=4.35):
 s=sweep(path,8.45,7.5)
 x=dt/2;L=0;ribs=[]
 for j,e in enumerate(path):
  while x<L+e.Length():
   a=(x-L)/e.Length()
   if a>.0001 and a<.9999:
    p=e.positionAt(a);t=e.tangentAt(a)
    ribs.append(cq.Solid.makeTorus(8.63,.87,p,t))
   x+=dt
  L+=e.Length()
 print('ribs',len(ribs),L,flush=True)
 a=s.fuse(*ribs,tol=2.e-5)
 print('done',len(a.Solids()),a.isValid(),flush=True)
 return a
