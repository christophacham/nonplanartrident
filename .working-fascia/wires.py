from model import *
from math import pi
from scipy.spatial.distance import cdist
p0=[[-78.4943,-9.402,-560.52],[-78.4943,-14.193,-553.681],[-78.7043,-24.145,-570.847],[-78.7043,-28.936,-564.008]]
def lane(i):
 x,y,z=p0[i];X=-109.4-7*i;Y=18.25;R=Y-y;cx=X+R
 u=np.linspace(0,1,240)
 L=x-cx+R*pi/2
 l=u*(L+8)
 f=np.clip((l-(x-cx))/R,0,pi/2)
 # ease down from strain relief to tie saddle
 e=np.clip(l/(L+8),0,1)
 return np.array([x-np.minimum(l,x-cx)-R*np.sin(f),y+R*(1-np.cos(f))+np.maximum(0,l-L),z+(-571.9-z)*np.where(e<0.5,2*e**2,1-2*(1-e)**2)]).T
def test():
 import trimesh as tr
 mm=tr.load('all.stl');points=[]
 wires=[]
 for i in range(4):
  a=lane(i)
  p=a[1:]-a[:-1];p=p/np.linalg.norm(p,axis=1)[:,None]
  print('bend R',i,1/max(np.linalg.norm(np.diff(p,axis=0),axis=1)/np.linalg.norm(np.diff(a,axis=0)[1:],axis=1)))
  b=np.concatenate([a,[[a[-1,0],y,a[-1,2]] for y in np.linspace(26.4,41,100)]])
  for j,v in enumerate(points): print('gap',i,j,cdist(b,v).min()-5)
  points.append(b)
  d=tr.proximity.ProximityQuery(mm).signed_distance(b)
  print("min wall",i,-max(d)-2.5,b[np.argmax(d)])
  print("crest gap",-max(d[(b[:,0]<-97.2)&(b[:,0]>-100.8)])-2.5)
  path=c.Wire.assembleEdges([c.Edge.makeSpline([c.Vector(*q) for q in a[::8]]+[c.Vector(*a[-1])],tangents=[c.Vector(-1,0,0),c.Vector(0,1,0)]), c.Edge.makeLine(c.Vector(*a[-1]),c.Vector(*b[-1]))])
  w=c.Workplane('YZ',origin=tuple(b[0])).circle(2.5).sweep(path,isFrenet=False).val()
  wires.append(w);w.exportStl('w%d.stl'%i,tolerance=.05,angularTolerance=.15)
  q=c.Shape.importBrep('all.brep')
  for j in q.intersect(w).Solids():show('hit',j)
 c.Compound.makeCompound(wires).exportBrep('wires.brep')
if __name__=='__main__':test()
