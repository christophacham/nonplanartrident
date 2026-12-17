import numpy as np,trimesh as tr,pickle,cadquery as cq
from pathlib import Path
root=Path('../.working-cpap')
origin=np.array([-195.004,153.251,-204.809])
obs={}
def tri(o):
 v,ff=o.tessellate(.06,.22)
 return tr.Trimesh(np.array([q.toTuple() for q in v]),ff)
for p in sorted(root.glob('3[12]_*.brep')):
 i=int(p.stem.split('_')[1])
 if p.stem[1]=='1' and i in (3,7):continue
 o=cq.Shape.importBrep(str(p))
 b=o.BoundingBox();print(p.stem,np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],2),flush=True)
 obs[p.stem]=tri(o)
for i,o in enumerate(cq.importers.importStep('../outputs/R2 250/Integrated CPAP/35 DownDraft - integrated CPAP.step').val().Solids()):
 o=o.translate(tuple(-origin));b=o.BoundingBox();print('35',i,np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],2),flush=True)
 obs['35_'+str(i)]=tri(o)
with open('head.pkl','wb') as f:pickle.dump({k:(np.array(v.vertices),np.array(v.faces)) for k,v in obs.items()},f)
