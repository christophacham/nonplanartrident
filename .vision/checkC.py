exec(open('mvcheck.py').read().split('with open(out')[0].replace('inner.pkl','newC.pkl'))
import trimesh as tm
from trimesh.collision import CollisionManager
import cadquery as cq
kit=CollisionManager()
for k,v,f,c in rec:kit.add_object(k,tm.Trimesh(v,f,process=False))
print('bounds',bounds(np.vstack([t[1] for t in rec])))
for nm in ['fixed','beam','head']:
 v,f=D[nm];v=v[:,:3].copy()
 if nm!='fixed':v[:,1]+=127.549
 print(nm,bounds(v))
 mask=(v[:,0]>-162)&(v[:,0]<-60)&(v[:,1]>295)&(v[:,2]<-130)&(v[:,2]>-265)
 i=f[mask[f].any(1)]
 if nm=='fixed':i=i[v[i,2].min(1)<-170.01]
 if len(i):
  m=tm.Trimesh(v,i,process=False);m.remove_unreferenced_vertices()
  print(nm,kit.min_distance_single(m,return_name=True),kit.in_collision_single(m,return_names=True),flush=True)
for ds in ['raster3','usable3','upper3']:
 d=np.load(root/(ds+'.npz'));best=[(12,'limit',0)]*4
 for x,xy in zip(d['x'],d['xy']):best=[min(a,b)for a,b in zip(best,run(x,xy))]
 print(ds,best,flush=True)
file='../outputs/R2 250/Hybrid Main/CAD/V37 Hybrid V2 installed.step'
solids=cq.importers.importStep(file).solids().vals()
for i,g in enumerate(solids):
 b=g.BoundingBox()
 if b.xmin<-65 and b.xmax>-163 and b.ymax>320 and b.zmax>-260:
  v,f=g.tessellate(.015,.13);m=tm.Trimesh([a.toTuple()for a in v],f,process=False)
  print('V37',i,kit.min_distance_single(m,return_name=True),flush=True)
