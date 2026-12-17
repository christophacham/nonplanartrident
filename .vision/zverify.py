from zem import *
import trimesh as tm
from trimesh.collision import CollisionManager
a=cq.importers.importStep(str(out/'71 ZEMNIO CEF.step')).solids().vals()
ref=pickle.load(open('zem.pkl','rb'))+[r for r in pickle.load(open('inner.pkl','rb'))if r[0].startswith('L')]
bounds=np.array([box(g)for g in a]);print(len(a),len(ref))
dev=0
for j,g in enumerate(a):
 k,v,f,c=ref[j];dev=max(dev,np.max(abs(bounds[j]-[v.min(0),v.max(0)])))
 for i in range(j):
  if (np.minimum(bounds[i,1],bounds[j,1])-np.maximum(bounds[i,0],bounds[j,0])).min()<.00001:continue
  volume=g.intersect(a[i]).Volume()
  if volume>1e-4:print('overlap',ref[i][0],k,volume,flush=True)
print('deviation',dev,flush=True)
for nm in ['C','E','F']:
 old=[g for name,g,_ in meshes(nm)]
 for i in range(13):
  assert abs(a['CEF'.index(nm)*13+i].Volume()-old[i].Volume())<.001
  back=a['CEF'.index(nm)*13+i]
  assert np.linalg.norm(np.asarray(back.Center().toTuple())-np.asarray(old[i].Center().toTuple()))<.001
print('39 camera volume and centre checks ok',flush=True)
kit=CollisionManager()
for k,v,f,c in ref[:39]:kit.add_object(k,tm.Trimesh(v,f,process=False))
bodies=cq.importers.importStep('../outputs/R2 250/Hybrid Main/CAD/V37 Hybrid V2 installed.step').solids().vals()
print('checking',len(bodies),flush=True)
closest=1e6
for i,g in enumerate(bodies):
 b=box(g)
 gaps=np.linalg.norm(np.maximum(0,np.maximum(bounds[:39,0]-b[1],b[0]-bounds[:39,1])),axis=1)
 closest=min(closest,gaps.min())
 if gaps.min()>20:continue
 m=tm.Trimesh(*tess(g),process=False)
 print('lift',i,kit.min_distance_single(m,return_name=True),flush=True)
print('closest broad bound',closest)
