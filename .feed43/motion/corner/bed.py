import cadquery as cq,numpy as np,os,pickle
from pathlib import Path
from OCP.BRepAdaptor import BRepAdaptor_Surface
def m(g):
 v,f=g.tessellate(.015,.13);return np.array([t.toTuple()for t in v]),np.array(f)
def box(g):
 b=g.BoundingBox();return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],5)
r=Path(os.environ['R2'])
a=cq.Assembly.load(str(r/'T-frame/T frame - level.step'))
d=[]
for i,(g,n,l,c)in enumerate(a):
 s=g.moved(l);d.append((n.split('/')[-1],m(s),None if c is None else c.toTuple()))
 print(i,n.split('/')[-1],box(s),flush=True)
pickle.dump(d,open('corner/bed.pkl','wb'))
