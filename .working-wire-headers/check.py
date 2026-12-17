from parts import *
import pi as routing
import sys
from trimesh.collision import CollisionManager
import math
def arc(pts,r):
 p=np.asarray(pts);a=[p[0]]
 for i in range(1,len(p)-1):
  v=p[i]-p[i-1];w=p[i+1]-p[i];l=np.linalg.norm(v);h=np.linalg.norm(w);v=v/l;w=w/h
  ang=np.arccos(np.clip(v@w,-1,1));k=np.tan(ang/2)
  if ang<1e-5:continue
  reach=min(r*k,.43*l,.43*h);rad=reach/k
  axis=np.cross(v,w);axis=axis/np.linalg.norm(axis)
  normal=np.cross(axis,v)
  b=p[i]-reach*v;cc=b+rad*normal
  for t in np.linspace(0,ang,20):a.append(cc-rad*normal*np.cos(t)+rad*v*np.sin(t))
 a.append(p[-1]);return np.asarray(a)
def tube(pts,r):
 ps=np.array(pts);T=np.diff(ps,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)
 T=np.vstack([T[0],T[1:]+T[:-1],T[-1]]);T/=np.linalg.norm(T,axis=1,keepdims=True)
 base=np.eye(3)[np.argmin(abs(T[0]))];V=[];F=[];N=24
 for k,t in enumerate(T):
  base=base-t*(base@t);base/=np.linalg.norm(base);cross=np.cross(t,base)
  for j in range(N):
   a=2*np.pi*j/N
   V.append(ps[k]+r*(base*np.cos(a)+cross*np.sin(a)))
   if k:
    p=k*N+j;q=k*N+(j+1)%N
    F.extend([(p-N,q-N,q),(p-N,q,p)])
 F.extend([(0,j+1,j) for j in range(1,N-1)])
 b=(len(ps)-1)*N;F.extend([(b,b+j,b+j+1) for j in range(1,N-1)])
 m=tr.Trimesh(V,F,process=False);m.fix_normals();return m
def collect(screen):
 wires={};ties=[]
 def add(k,g,l,c,d,p,bend=6):
  mm=tube(arc(p,bend),d/2)
  wires[k]=mm
 def tie(k,p,axis,r):ties.append((k,p,axis,r))
 routing.build(add,tie,screen);routing.usb(add,tie)
 return wires,ties
def meshpool():
 pool=pi()
 pool['front']=tr.load(Path.home()/'Downloads'/'R2 51C front with Pi ties.stl')
 pool['frame']=tr.load('frame.stl')
 for n,m in bay().items():
  if m.bounds[0,1]>97:continue
  if m.bounds[0,0]>-120:continue
  pool[n]=m
 pool['case54']=tr.load('../outputs/R2 250/54 RS25 enclosure.stl')
 pool['56']=tr.load('../.working-fascia/build/56.stl').apply_translation([-195,0,0])
 for n,m in load('R2 50B four-panel comparison.zip').items():
  if m.bounds[0,1]>97:continue
  pool[n]=m
 return pool
def filtered(m,obs,limit=5):
 a,b=m.bounds;cm=CollisionManager();cm.add_object('wire',m)
 for n,w in obs.items():
  if (a-limit>w.bounds[1]).any() or (b+limit<w.bounds[0]).any():continue
  d=cm.min_distance_single(w)
  if d<limit:
   print('   ',n,'%.2f'%d, end='')
   if d<.005:
    ok,cs=cm.in_collision_single(w,return_data=True)
    if ok:print('  HIT',np.mean([k.point for k in cs],axis=0).round(2),end='')
   print()
if __name__=='__main__':
 pool=meshpool()
 for screen in sys.argv[1:]:
  print(screen)
  wires,ties=collect(screen)
  for k,v in wires.items():
   print(k);filtered(v,{**pool,**{n:m for n,m in wires.items() if n<k}},3)
  for k,p,axis,r in ties:
   v=tr.creation.cylinder(radius=r,segment=np.array([p,p])+np.array([-1.8,1.8])[:,None]*axis)
   print(k);filtered(v,pool,2)
