from trilift import *
import route,snap,routing,trimesh
import json
from pathlib import Path
d=Path('install120')
print('ctrl',routing.B,routing.u)
ps=revised()
t0=origin120
def tm(g):
 a,b=g.tessellate(.025,.16)
 return trimesh.Trimesh(np.array([q.toTuple() for q in a]),b)
bed=trimesh.collision.CollisionManager()
fixed=trimesh.collision.CollisionManager()
z=trimesh.collision.CollisionManager()
for n,g,c,m,k in ps:
 if m=='bed':bed.add_object(n,tm(g))
 elif m=='z'and k==2:z.add_object(n,tm(g))
for tt in ['deck','housing','bay']:
 for n,c,m,l,g in groups(tt):fixed.add_object(n,tm(g))
for n,g,c,m in route.active():
 if 'bay' in n:continue
 if m=='bed':
    print(n,bed.in_collision_single(tm(g),return_names=True))
    bed.add_object(n,tm(g))
for t,h,l in [(20,5,0),(0,0,65),(0,0,0),(15,330,0),(15,330,15),(10,330,35)]:
 R,O,dz,slide,T,e=compute(t,h,l)
 m={'bed':(R,O),'z2':(np.eye(3),np.array([0,0,dz[2]]))}
 a=snap.wire(m);p=tm(a)
 print(t,h,l,dz,'harness',a.isValid(),'tail',p.bounds.round(3))
 print('bed',bed.in_collision_single(tm(old.moving(a,R.T,-R.T@O)),return_names=True))
 print('fork',z.in_collision_single(tm(a.translate((0,0,-dz[2]))),return_names=True))
 print('fixed',fixed.in_collision_single(p,return_names=True))
