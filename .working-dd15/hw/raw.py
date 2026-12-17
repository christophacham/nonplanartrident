import cadquery as cq,os,sys,trimesh as tm,numpy as np,pickle
from pathlib import Path
f=next(Path(os.environ['ROOT']).glob('outputs/R2 250/10*.step'))
g=cq.importers.importStep(str(f)).val()
print('loaded',len(g.Solids()),flush=True)
shapes=[]
for i,s in enumerate(g.Solids()):
 b=s.BoundingBox()
 bounds=np.array([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax])
 if max(bounds[3:]-bounds[:3])<6:continue
 print(i,bounds.round(1).tolist(),file=open('raw.txt','a'))
 v,f=s.tessellate(.12,.42)
 if len(f)>0:shapes.append((i,str(i),'',bounds,tm.Trimesh(np.array([p.toTuple() for p in v]),np.array(f))))
pickle.dump(shapes,open('raw.pkl','wb'))
