import numpy as np, trimesh as tm, os, pickle, fcl, math
from pathlib import Path
here=Path(__file__).resolve().parent.parent
def get(name):return pickle.load((here.parent/(name+'.pkl')).open('rb'))
def merge(shapes): return tm.util.concatenate([z[4] for z in shapes])
def bvh(m):
 a=fcl.BVHModel();a.beginModel(len(m.faces),len(m.vertices));a.addSubModel(np.array(m.vertices,dtype=float),np.array(m.faces,dtype=np.int32));a.endModel();return fcl.CollisionObject(a)
def pack(rows):return bvh(merge(rows))
C=np.array([-195.,155.8,-340])
P=np.array([[-120,-85,0],[120,-85,0],[0,120,0]],float)
dir=-P/np.linalg.norm(P,axis=1)[:,None]
def pose(tilt,heading):
 t,d=math.radians(tilt),math.radians(heading)
 u,v=math.cos(d),math.sin(d)
 s,c=math.sin(t),math.cos(t)
 xx,yy,xy=1-(1-c)*u*u,1-(1-c)*v*v,-(1-c)*u*v
 k=85/120
 yaw=math.atan2((205*k-120)*xy,120*xx+205*k*yy)
 a,b=math.cos(yaw),math.sin(yaw)
 R=np.array([[a*xx-b*xy,a*xy-b*yy,(a*u-b*v)*s],[b*xx+a*xy,b*xy+a*yy,(b*u+a*v)*s],[-s*u,-s*v,c]])
 o=np.array([-120*R[0,1],85*(R[1,1]-R[0,0]),0])
 offsets=P@R.T+o-P
 return R,C+o-R@C,offsets[:,2],(offsets*dir).sum(1)
I=np.eye(3)
def place(q,z=0,R=I,o=np.zeros(3)): q.setTransform(fcl.Transform(np.ascontiguousarray(R),o+[0,0,z]))
def test(a,b):return bool(fcl.collide(a,b,fcl.CollisionRequest(num_max_contacts=1),fcl.CollisionResult()))
def distance(a,b):return fcl.distance(a,b,fcl.DistanceRequest(),fcl.DistanceResult())
lift=get('20');chassis=get('10')
def group(a,b):return pack([x for x in lift if a<=x[0]<b])
bed=group(0,16);plate=group(0,10); posts=pack([x for x in lift if x[0] in (11,13,15)]);balls=pack([x for x in lift if x[0] in (10,12,14)])
holders=[group(i,i+31) for i in [16,47,78]]
holderEx=[pack([x for x in lift if i<=x[0]<i+31 and x[0] not in (i+1,i+2)]) for i in [16,47,78]]
sides=pack(get('40')+get('41'))
fixed=pack([v for v in chassis if v[0] not in (576,577,578,579,584,585,586,587,588,617) and '/11 R2 gantry' not in v[1] and '16 R2 spool' not in v[1]])
beamBolts=set(range(287,293))|set(range(334,347))
xy=pack([v for v in chassis if v[0] not in beamBolts and '/11 R2 gantry' in v[1] and not 157<=v[0]<=271 and v[0] not in (361,362)])
beam=pack([v for v in chassis if v[0] in beamBolts or 157<=v[0]<=271 and not 261<=v[0]<=269])
carriage=pack([v for v in chassis if 261<=v[0]<=269])
def pairs(t,d,lift=0,shift=(0,0)):
 R,o,dz,sl=pose(t,d)
 for p in (plate,posts,balls,bed):place(p,lift,R,o)
 place(beam,o=np.array([0,shift[1],0]))
 place(carriage,o=np.array([*shift,0]))
 yield 'bed-frame',bed,fixed
 yield 'bed-sideduct',bed,sides
 yield 'bed-beam',bed,beam
 yield 'bed-carriage',bed,carriage
 yield 'bed-gantry',bed,xy
 for k,(q,n) in enumerate(zip(holders,holderEx)):
  place(q,lift+dz[k]);place(n,lift+dz[k])
  yield 'plate'+str(k),plate,q
  yield 'post'+str(k),posts,q
  yield 'ball'+str(k),balls,n
  yield 'lift-cool'+str(k),q,sides
def hits(t,d,lift=0,shift=(0,0)):
 R,o,dz,sl=pose(t,d)
 return [n for n,a,b in pairs(t,d,lift,shift) if test(a,b)]+(['guide length'] if max(sl)>87 or min(sl)<-23 else [])
if __name__=='__main__':
 import csv
 ref=np.loadtxt(os.path.join(os.environ['ROOT'],'outputs/R2 250/Bed sweep.csv'),delimiter=',',skiprows=1)
 print('diff',max(np.max(np.abs(np.concatenate(pose(t,d)[2:])-s)) for t,d,*s in ref),flush=True)
 print('base',hits(0,0),flush=True)
 first={}
 for t in [15,20,25,29,30]+list(range(31,46)):
  ds=range(0,360,5)
  measures=np.array([np.concatenate(pose(t,d)[2:]) for d in ds])
  hh=[(d,hits(t,d)) for d in ds]
  for d,errs in hh:
   for name in errs:first.setdefault(name,(t,d))
  print('tilt',t,'height spread',np.ptp(measures[:,:3],axis=1).max().round(2),'slide',np.round([measures[:,3:].min(),measures[:,3:].max()],2),'collisions',sum(bool(o) for _,o in hh),next(((d,o) for d,o in hh if o),''),flush=True)
 print(first,flush=True)
