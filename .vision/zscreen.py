exec(open('mvcheck.py').read().split('with open(out')[0].replace('inner.pkl','zem.pkl'))
import trimesh as tm
from trimesh.collision import CollisionManager
import cadquery as cq
kit=CollisionManager()
for k,v,f,c in rec:kit.add_object(k,tm.Trimesh(v,f,process=False))
for nm in ['head','beam']:
 v,f=D[nm];v=v[:,:3]
 lo=v[f].min(1)+[-125 if nm=='head' else 0,-122.451,0];hi=v[f].max(1)+[125 if nm=='head' else 0,127.549,0]
 for name in 'CEF':
  m=np.vstack([v for k,v,f,c in rec if k[0]==name]);a=m.min(0);b=m.max(0)
  z=np.min(np.linalg.norm(np.maximum(0,np.maximum(lo-b,a-hi)),axis=1));print(nm,name,'conservative swept AABB gap',z,flush=True)
for ds in ['raster3','usable3','upper3']:
 d=np.load(root/(ds+'.npz'));best=[(12,'limit',0)]*4
 for x,xy in zip(d['x'],d['xy']):best=[min(a,b)for a,b in zip(best,run(x,xy))]
 print(ds,len(d['x']),best,flush=True)
file='../outputs/R2 250/Hybrid Main/CAD/V37 Hybrid V2 installed.step'
solids=cq.importers.importStep(file).solids().vals()
for i,g in enumerate(solids):
 b=g.BoundingBox()
 if b.zmax>-261 and ((b.xmax>-160 and b.ymax>320)or ((b.xmin<-325 or b.xmax>-65) and b.ymin<55)):
  v,f=g.tessellate(.022,.16);m=tm.Trimesh([a.toTuple()for a in v],f,process=False)
  print('V37',i,kit.min_distance_single(m,return_name=True),flush=True)
