from model import *
import json,os,io,zipfile
from pathlib import Path
out=Path('kit');out.mkdir(exist_ok=True)
names=['01 Controller and BLDC','02 Power','03 Front corner','04 Rear corner','Test A - screw half','Test B - insert half','Test C - bridge']
def local(m):
 m=m.copy()
 m.apply_transform(np.diag([-1.,1.,-1.,1.]))
 m.apply_translation([-195,-195,-500])
 m.merge_vertices(digits_vertex=5);m.update_faces(m.nondegenerate_faces()&m.unique_faces());m.remove_unreferenced_vertices()
 if not m.is_volume:m.fill_holes()
 return m
def savepart(m,i):
 t=local(m);fn=out/(names[i]+'.stl');t.export(fn)
 q=tr.load(fn)
 print(i,fn,q.is_volume,len(q.split(only_watertight=False)),q.bounds.round(4),round(q.volume,2),flush=True)
 assert q.is_volume and q.nondegenerate_faces().all() and q.unique_faces().all() and abs(q.bounds[0,2])<0.001 and len(q.split())==1
