from pathlib import Path
import numpy as np,os,sys,math
import cadquery as cq
import trimesh as tm
from scipy.spatial.transform import Rotation
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
ROOT=Path(__file__).resolve().parent

from geometry import pose,bflat
out=ROOT.parent/'Rebuilt'
teal='20D2BC';black='282e34';charcoal='454951';gold='c69049'
def placed(a,d,lift=0):
 r,t,b=pose(a,d)
 dest=t+r@[0,85,0]+np.array([-390,0,-78.715+lift])
 origin=dest-r@np.r_[-195.,155.8,-340.]
 h=(b-bflat)[2,2]+lift
 return r,origin,h
def reference(i):
 a,d,h=[(25,90,-110),(0,0,0),(15,330,None),(20,270,90)][i]
 return placed(a,d,0 if h is None else h-placed(a,d)[2])
def moved(g,r,o):
 v=Rotation.from_matrix(r).as_rotvec(degrees=True)
 if np.linalg.norm(v)>1e-6:g=g.rotate((0,0,0),tuple(v),np.linalg.norm(v))
 return g.translate(tuple(o))
def box(a,b,r=0,axis='Z'):
 w=cq.Workplane('XY',origin=a).box(*(np.array(b)-a),centered=False)
 if r:w=w.edges('|'+axis).fillet(r)
 return w.val()
def rod(a,b,r):
 u=np.array(b)-a
 return cq.Solid.makeCylinder(r,np.linalg.norm(u),tuple(a),tuple(u))
def bends(p,wire):
 v=np.asarray(p,dtype=float);last=v[0];edge=[]
 for i in range(1,len(v)-1):
  a,b=v[i]-v[i-1],v[i+1]-v[i]
  la,lb=np.linalg.norm(a),np.linalg.norm(b)
  a/=la;b/=lb
  if np.linalg.norm(a-b)<1e-6:continue
  t=math.acos(float(np.clip(a@b,-1,1)))/2
  length=min(.465*min(la,lb),24*math.tan(t))
  rad=length/math.tan(t)
  assert rad>wire+.05,(i,v[i],rad,wire)
  p0=v[i]-length*a;p2=v[i]+length*b
  p1=v[i]+(b-a)*(rad*(1/math.cos(t)-1)/np.linalg.norm(b-a))
  if np.linalg.norm(p0-last)>1e-5:edge.append(cq.Edge.makeLine(tuple(last),tuple(p0)))
  edge.append(cq.Edge.makeThreePointArc(cq.Vector(*p0),cq.Vector(*p1),cq.Vector(*p2)))
  last=p2
 edge.append(cq.Edge.makeLine(tuple(last),tuple(v[-1])))
 return edge
def tube(p,r):
 ed=bends(p,r)
 sec=cq.Wire.makeCircle(r,ed[0].startPoint(),ed[0].tangentAt(0))
 path=cq.Wire.assembleEdges(ed)
 g=cq.Solid.sweep(sec,[],path,makeSolid=True,isFrenet=False)
 assert g.isValid() and g.Volume()>0
 return g
def comp(g):
 g=g.clean()
 assert len(g.Solids())==1 and g.isValid()
 return g.Solids()[0]
def mesh(g):
 v,f=g.tessellate(.016,.12)
 return tm.Trimesh([a.toTuple() for a in v],f,process=False)
def bounds(g):
 b=g.BoundingBox()
 return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
def overlap(a,b):
 x,y=bounds(a);z,w=bounds(b)
 if any((y<=z+.0001)|(x>=w-.0001)):return 0.
 return sum(t.Volume()for t in a.intersect(b).Solids())

def export(its,title,fn):
 ass=cq.Assembly(name=title)
 for i,(n,g,c) in enumerate(its):
  ass.add(comp(g),name=f'{i+1:02d} {n}',color=cq.Color(*(v/255 for v in bytes.fromhex(c))))
 ass.export(str(fn),write_pcurves=False)
 a=cq.importers.importStep(str(fn)).val()
 print(fn,len(a.Solids()),a.isValid(),flush=True)
