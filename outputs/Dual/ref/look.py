from read import *
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import trimesh as tm
def mesh(s):
 v,f=s.tessellate(.01,.08)
 return tm.Trimesh([p.toTuple() for p in v],f)
m=[mesh(ref(i)) for i in [5,7,1,0]]
fig,axes=plt.subplots(3,2,figsize=(14,12))
for ax,(axis,p,a) in zip(axes.ravel(),[(0,-4,[0,1,2]),(0,24,[0,1,2]),(0,-8,[2]),(2,3,[2]),(2,190.95,[0,1,2]),(2,195,[2,3])]):
 for j in a:
  s=m[j].section(plane_normal=np.eye(3)[axis],plane_origin=np.eye(3)[axis]*p)
  if not s:continue
  for l in [np.vstack([np.vstack([e.discrete(s.vertices),[np.nan]*3]) for e in s.entities])]:
   y,z=np.delete(l,axis,axis=1).T
   if axis==2:y,z=z,y
   ax.plot(y,z,c=['#cb3e4f','#1453a0','#1c9e7f','#db811b'][j],lw=.9)
 ax.axis('equal');ax.set_title('xyz'[axis]+str(p));ax.grid(alpha=.2)
plt.tight_layout();plt.savefig('ref/cuts.png',dpi=100)
for i in [1,7,5]:
 for f in ref(i).Faces():
  b=bounds(f)
  if f.geomType()=='PLANE' and f.Area()>1300 and (abs(b[4])<.1 or (b[0]==b[1] and b[0]<-5)):
   print(i,b)
   for w in f.Wires():print('wire',bounds(w))
