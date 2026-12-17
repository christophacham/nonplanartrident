import cadquery as cq,runpy,itertools,trimesh as tm
from pathlib import Path
lib=runpy.run_path('hook/39F.py')
a=[x[1] for x in lib['components']()]
b=[cq.Shape.importBrep('saddle/%s.brep'%i).translate((157.6,-376,160))for i in range(3)]
r=cq.Shape.importBrep('../.working-bed-frame/r6471.brep').translate((195,-70.8,233.35))
for name,v,rail in [('39F',a,r.rotate((0,0,0),(0,1,0),90)),('42B',b,r.rotate((0,0,0),(1,0,0),90))]:
 for (i,x),(j,y) in itertools.combinations(enumerate(v+[rail]),2):
  vol=sum(z.Volume()for z in x.intersect(y).Solids())
  print(name,i,j,round(vol,5))
 for g in v:
  t=g.BoundingBox();print([round(q,2) for q in [t.xmin,t.xmax,t.ymin,t.ymax,t.zmin,t.zmax]])
for x in [*Path('hook').glob('*.stl'),*Path('saddle').glob('*.stl')]:
 m=tm.load(x);print(x,m.is_volume,m.body_count)
