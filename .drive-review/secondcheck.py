from inspection import *
from shapely.geometry import Polygon
from shapely.affinity import rotate
C=[g for n,g,c in solidset('cart')]
def gear(j):
 f=max([f for f in C[j].Faces() if f.geomType()=='PLANE'],key=lambda t:t.Area())
 v=np.array([i.toTuple() for i in f.outerWire().Vertices()])
 q=np.arctan2(v[:,2]-87,v[:,0]-(-5 if j==37 else 5))
 return Polygon(v[q.argsort()][:,[0,2]])
a=gear(37);b=gear(40)
datalist=[]
for d in np.linspace(0,22.5,91):
 x=rotate(a,d,origin=(-5,87))
 def first(s):
  lo=0;hi=10
  for i in range(20):
   da=(hi+lo)/2
   y=rotate(b,-d+s*da,origin=(5,87))
   if x.intersects(y):hi=da
   else:lo=da
  return lo
 datalist.append([d,first(-1),first(1)])
rr=np.array(datalist)
print('free angle range sychronizing wheels holding main still:',rr[:,1:].sum(1).min(),rr[:,1:].sum(1).max(),'pitch zero',rr[0],flush=True)
a=np.arange(1.70,1.81,.01)
def ext(h):return C[43].isInside(cq.Vector(.6,0,h))
for z in [80,81,81.1,81.11,82,87,92.89,92.9,93,94]:
 print(z,ext(z),C[43].isInside(cq.Vector(1.3,0,z)))
np.savetxt(dest/'Twin gear phase play.csv',rr,fmt='%.7f',delimiter=',',comments='',header='Rotation input deg,Idler negative to flank deg,Idler positive to flank deg')
