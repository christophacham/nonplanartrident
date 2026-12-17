from finalstudy import *
import cadquery as cq
import trimesh as tr
from trimesh.collision import CollisionManager
assembly=cq.Assembly(name='Study only')
phys={}
def add(item,n,c,show=True):
 assembly.add(item,name=n,color=cq.Color(c))
 if show:
  v,f=item.tessellate(.05,.18)
  phys[n]=tr.Trimesh(np.array([a.toTuple()for a in v]),np.array(f))
for j in range(6):
 p,R,F=project(*cams[keys[j]])
 p=p.astype(float);front=R[-1];back=-front
 plane=cq.Plane(origin=tuple(p),xDir=tuple(R[0]),normal=tuple(back))
 case=cq.Workplane(plane).workplane(offset=11).rect(48,48).extrude(32).edges('|'+('Z' if j==3 else 'Z')).vals() if False else cq.Workplane(plane).workplane(offset=11).rect(48,48).extrude(32).val()
 case=case.fillet(2,case.Edges())
 add(case,ids[j]+' '+names[j]+' placeholder','steelblue')
 add(cq.Solid.makeCylinder(9,11,tuple(p),tuple(back)),ids[j]+' Lens','midnightblue')
 add(cq.Solid.makeCylinder(.65,norm(p-cams[keys[j]][1]),tuple(p),tuple(front)),ids[j]+' Axis reference','turquoise',False)
for j,(p,q) in enumerate(bars):
 dv=np.array(q)-p;v=unit(dv);u=ctr-(np.array(p)+q)/2;u=unit(u-v*(v@u))
 plane=cq.Plane(origin=tuple(p),normal=tuple(v),xDir=tuple(u))
 add(cq.Workplane(plane).rect(12,16).extrude(norm(dv)).val(),'Bar '+str(j+1),'orange')
dest=str(out/'Placement study.step')
assembly.export(dest)
b=cq.importers.importStep(dest)
print('verified',len(b.solids().vals()),all(x.isValid() for x in b.solids().vals()))
cm=CollisionManager()
for k,m in phys.items():cm.add_object(k,m)
print(cm.in_collision_internal(return_names=True))
v,f=D['fixed'];print(cm.min_distance_single(tr.Trimesh(v[:,:3],f,process=False),return_name=True))
g=np.mgrid[0:251:5,0:251:5].T.reshape(-1,2)
Q=np.c_[g+[-320,30.8],np.full(len(g),-213.35)]
for j in range(6):
 p,R,F=project(*cams[keys[j]])
 mesh=tr.util.concatenate([m for k,m in phys.items() if not k.startswith(ids[j]+' ')])
 r=cast(tri(mesh.vertices,mesh.faces),np.broadcast_to(p,Q.shape),Q-p)
 print(ids[j],(r['tfar']<=1).sum())
