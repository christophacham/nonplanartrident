from arm import *
from scipy.spatial import ConvexHull
from shapely.geometry import Polygon,box as rect
for k in 'CEFG':
 p,R=axes(k);fl=setup[k][-1]
 rec=pickle.load(open('r7/'+k+'.pkl','rb'))
 for j,(name,v,f,c)in enumerate(rec[:7]):
  q=(v-p)@R
  for foc in [2.8,fl]:
   r=q[q[:,2]<-.02]
   if len(r)<4:continue
   r=r[:,:2]*(-foc/r[:,2:3])
   poly=Polygon(r[ConvexHull(r).vertices]);view=rect(-2.8,-1.575,2.8,1.575)
   if poly.intersects(view):print(k,name,foc,'conservative box',poly.intersection(view).bounds)
 print(k,'checked')
