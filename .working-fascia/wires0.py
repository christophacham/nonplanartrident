from model import *
from math import pi
from scipy.spatial.distance import cdist
p0=[[-78.4943,-9.402,-560.52],[-78.4943,-14.193,-553.681],[-78.7043,-24.145,-570.847],[-78.7043,-28.936,-564.008]]
def lane(i):
 x,y,z=p0[i];X=-109.4-7*i;Y=16.5;R=Y-y;cx=X+R
 u=np.linspace(0,1,240)
 L=x-cx+R*pi/2
 l=u*L
 f=np.maximum(0,(l-(x-cx))/R)
 # ease down from strain relief to tie saddle
 e=np.clip((l-2)/(L-2),0,1)
 return np.array([x-np.minimum(l,x-cx)-R*np.sin(f),y+R*(1-np.cos(f)),z+(-571.6-z)*e**2*(3-2*e)]).T
def test():
 import trimesh as tr
 mm=tr.load('all.stl');points=[]
 wires=[]
 for i in range(4):
  a=lane(i)
  p=a[1:]-a[:-1];p=p/np.linalg.norm(p,axis=1)[:,None]
  print('bend R',i,1/max(np.linalg.norm(np.diff(p,axis=0),axis=1)/np.linalg.norm(np.diff(a,axis=0)[1:],axis=1)))
  b=np.concatenate([a,[[a[-1,0],y,a[-1,2]] for y in np.linspace(16.6,42,100)]])
  for j,v in enumerate(points): print('gap',i,j,cdist(b,v).min()-5)
  points.append(b)
  d=tr.proximity.ProximityQuery(mm).signed_distance(b)
  print('min wall',i,-max(d)-2.5,b[np.argmax(d)])
  path=c.Wire.assembleEdges([c.Edge.makeSpline([c.Vector(*q) for q in a[::8]]+[c.Vector(*a[-1])],tangents=[c.Vector(-1,0,0),c.Vector(0,1,0)]), c.Edge.makeLine(c.Vector(*a[-1]),c.Vector(*b[-1]))])
  w=c.Workplane('YZ',origin=tuple(b[0])).circle(2.5).sweep(path,isFrenet=False).val()
  wires.append(w);w.exportStl('w%d.stl'%i,tolerance=.05,angularTolerance=.15)
  q=c.Shape.importBrep('all.brep')
  for j in q.intersect(w).Solids():show('hit',j)
 c.Compound.makeCompound(wires).exportBrep('wires.brep')
if __name__=='__main__':test()
