import cadquery as q,numpy as np
def b(g):
 a=g.BoundingBox()
 return np.array([a.xmin,a.ymin,a.zmin,a.xmax,a.ymax,a.zmax]).round(3)
for p in ['rail','block']:
 s=q.importers.importStep(p+'.stp').val()
 print(p,b(s),len(s.Solids()),s.isValid())
 for i,t in enumerate(s.Solids()):
  print(i, b(t),len(t.Faces()),t.Volume())
  for f in t.Faces():
   if f.geomType()=='CYLINDER':
    r=f._geomAdaptor().Radius()
    if r>=1.105:print('cyl',round(r,3),b(f))
