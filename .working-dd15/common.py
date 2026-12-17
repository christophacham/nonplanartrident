import os, cadquery as cq, numpy as np, trimesh as tm, manifold3d as mf
from OCP.BRepAdaptor import BRepAdaptor_Surface
from pathlib import Path
root=Path(os.environ['ROOT'])
base=root/'outputs'/'R2 250'
out=root/'outputs'/'DownDraft15';out.mkdir(exist_ok=True)
def box(g):
 b=g.BoundingBox();return np.array([b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax])
def ref(i):return cq.Shape.importBrep(f'ref{i}.brep')
def cover():return cq.importers.importStep(str(root/'outputs/DownDraft14/DD14 - Nonplanar 4010.step')).val().Solids()[0]
def current(i):return cq.Shape.importBrep(f'hw{i}.brep')
def mk(i):
 m=tm.load(next(base.glob(str(i-3)+' *.stl')));m.apply_translation([195.004,-153.251,204.809]);return m
def mesh(g,tol=.004):
 v,f=g.tessellate(tol,.085);return tm.Trimesh(np.array([i.toTuple() for i in v]),np.array(f))
def M(t):return mf.Manifold(mf.Mesh(t.vertices.astype('f'),t.faces.astype('uint32')))
if __name__=='__main__':
 a=cq.importers.importStep(str(next((root/'StealthChanger DownDraft').glob('V4*.step')))).val()
 for i,p in enumerate(a.Solids()):
  if i in [10,31,32,34,35,37,39,40,41,42,56]:p.exportBrep('ref%d.brep'%i)
 for i in [34,40]:
  for f in ref(i).Faces():
   if f.geomType()!='CYLINDER':continue
   s=BRepAdaptor_Surface(f.wrapped).Cylinder();n=np.array(s.Axis().Direction().Coord());b=box(f);p=np.round(s.Location().Coord(),3)
   if abs(n[0])>.98 and p[1]<-23 and 24<p[2]<30:print(i,'X axis',round(s.Radius(),3),p[1:],np.round(b[:2],3),flush=True)
 b=cq.importers.importStep(str(next(base.glob('31*.step')))).val()
 for i,p in enumerate(b.Solids()):
  if i<56 and i not in [55]:p.translate((195.004,-153.251,204.809)).exportBrep('hw%d.brep'%i)
