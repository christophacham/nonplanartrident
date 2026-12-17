from testfit import *
import sys
for tag in sys.argv[1:]:
 L=inputs(tag)
 for k,l in enumerate(L[1:]):
  if k==1:continue
  g=l[0][1]
  for i,(n,s,c) in enumerate(l[1:],1):
   v=contact(g,s)
   if v>.0005:print('clash',k,i,n,v,flush=True)
  for j,(p,a) in enumerate(axes(k)):
   v=contact(sleeve(p,a,1.6999,-.5,7),g)
   w=contact(sleeve(p,a,3.1499,7,40),g)
   if v>.0005 or w>.0005:print('hole',k,j,v,w,flush=True)
  for i,(x,y) in enumerate(NUT[k]+np.array([[8.1315,0],[-8.1315,0],[0,8.1315],[0,-8.1315]])):
   v=contact(g,tube(x,y,-31.5,-25.8,2.199))
   if v>.0005:print('flange',k,i,v,flush=True)
  print('done',tag,k,flush=True)
