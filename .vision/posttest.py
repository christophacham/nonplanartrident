import trimesh as tm
from trimesh.collision import CollisionManager
import numpy as np,pickle
from pathlib import Path
import cadquery as cq
items=pickle.load(open('inner.pkl','rb'));cm=CollisionManager()
for k,v,f,c in items:
 if k[0] in 'EF':cm.add_object(k,tm.Trimesh(v,f,process=False))
s=cq.importers.importStep(str(Path.home()/'Downloads/V37 Hybrid V2 lift - Main 258.step')).solids().vals()
for i,t in enumerate(s):
 b=t.BoundingBox()
 if b.zmax<-260 or b.ymin>30:continue
 v,f=t.tessellate(.06,.15);m=tm.Trimesh([p.toTuple()for p in v],f,process=False)
 q,nm=cm.min_distance_single(m,return_name=True)
 print(i,q,nm,flush=True)
