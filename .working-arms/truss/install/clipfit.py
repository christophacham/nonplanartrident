from scan import *
from revise42 import revised,mesh,export
import cadquery as cq
result=[]
rail=wrap(combined(groups[2]))
eco=cq.Shape.importBrep('eco.brep').Solids()[15]
print('bar',eco.BoundingBox().xmin)
for x in [-174.,-167.,-166.,-165.5,-165.,-164.5,-164]:
 p=revised(x)
 # cable below the rear keeper
 meshlist=[mesh(p[j]) for j in [1,10,11]]
 v,f=meshlist[0];f=f[v[f,2].min(axis=1)<-190]
 vx,inverse=np.unique(f.ravel(),return_inverse=True)
 meshlist[0]=(v[vx],inverse.reshape(-1,3))
 wh=wrap(combined(meshlist))
 # support contact with Eco rear bracket
 pad=p[11];footprint=pad.Volume()/.4
 area=pad.translate((0,.12,0)).intersect(eco).Volume()/.12
 near=[]
 b=hull(meshlist)
 for i,item in fixed.items():
  if i in (173,322,261,131) or bboxgap(bounds(item[0]),b)>10:continue
  a=wrap(item)
  dist=distance(a,wh)
  near.append((round(dist,4),i))
 print('x',x,'bracket contact',round(area/footprint,6),sorted(near)[:6],flush=True)
 for lab,part in zip(('cable','clip','pad'),meshlist):
  w=wrap(part)
  info=[]
  for h in np.arange(-110,90.1,.5):
   setz(rail,h)
   info.append((distance(w,rail),h))
  print(lab, min(info),'contact samples',sum(g<=0 for g,h in info),flush=True)
