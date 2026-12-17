from fit import *
import sys
from pathlib import Path
def boundary():
 N=55
 def quarter(x,y,phase):
  for a in np.linspace(phase,phase+np.pi/2,N):
   yield (x,y),(np.cos(a),np.sin(a))
 for sx in [-1,1]:
  for x in np.linspace(-66.7,66.7,150):yield(x,-45.73+sx*40.73),(0,sx)
  for y in np.linspace(-86.46,-5,110):yield(sx*66.7,y),(sx,0)
 for i,(x,y) in enumerate(((66.7,-5),(-66.7,-5),(-66.7,-86.46),(66.7,-86.46))):
  yield from quarter(x,y,i*np.pi/2)
center,norm=map(np.asarray,zip(*boundary()))
def positions(d,w): return np.column_stack([center+norm*(d+5),np.full(len(center),w)])
def rays(mesh,x,n):
 a=mesh.ray.intersects_first(x,n)
 h,i,j=mesh.ray.intersects_location(x,n,multiple_hits=False)
 d=np.full(len(x),np.nan)
 d[i]=np.linalg.norm(h-x[i],axis=1)
 return d
def audit(m,name):
 print(name,'valid',m.is_volume,m.euler_number,m.volume,m.bounds,flush=True)
 assert m.is_volume and m.body_count==1
 f=toglass(m)
 # Using only nearby triangles accelerates the ray checks.
 u=f.triangles
 k=np.where((u[:,:,2].max(1)>-1.8)&(u[:,:,0].max(1)>-74)&(u[:,:,0].min(1)<74)&(u[:,:,1].min(1)<2)&(u[:,:,1].max(1)>-93))[0]
 t=f.submesh([k],append=True)
 print('facets',len(t.faces))
 for w in [-.69,-.41,-.01,.25]:
  ds=rays(t,positions(0,w),np.column_stack([norm,np.zeros(len(norm))]))
  print('edge',w,len(ds),sum(np.isnan(ds)),np.round([np.nanmin(ds),np.nanmax(ds)],5),[(round(np.nanmin(g),4),round(np.nanmax(g),4)) for g in np.split(ds,[150,260,410,520])],flush=True)
  assert np.isfinite(ds).all() and np.abs(ds-.60).max()<.016
 for delta in [0,.08,.30,.56]:
  a=positions(delta,.19)
  ds=rays(t,a,np.tile([0,0,-1],(len(norm),1)))
  print('backing from face at offset',delta,len(ds),sum(np.isnan(ds)),np.round([np.nanmin(ds)-.19,np.nanmax(ds)-.19],5),flush=True)
  assert np.isfinite(ds).all() and np.abs(ds-1.14).max()<.005
 cm=tm.collision.CollisionManager();cm.add_object('rim',m)
 print('glass',cm.min_distance_single(M['2727 Pi and display']))
 assert .249 < cm.min_distance_single(M['2727 Pi and display'])<.251
 print('intersections',[(n,o.intersection(m).volume if o.is_volume else 'not closed') for n,o in M.items() if cm.in_collision_single(o)],flush=True)
 for x in (-51.85,51.85):
  for y in (-20.23,-71.23):
   for r,h,z in [(1.25,-14.5,-10.396),(2.65,-105,-12.82)]:
    c=tm.creation.cylinder(radius=r,segment=[[x,y,h],[x,y,z]])
    assert not tm.collision.CollisionManager().in_collision_single(c) if False else abs(c.intersection(f).volume)<.0001
 print('M2.5 mounting paths and driver access clear',flush=True)
 for n in ['leftshell','rightshell','leftpad','rightpad']:
  o=tm.load('../.working-fascia/build/'+n+'.stl');print(n,cm.min_distance_single(o));assert not cm.in_collision_single(o)
 print('PASS',flush=True)
if __name__=='__main__':
 for fn in sys.argv[1:]:audit(tm.load(fn),fn)
