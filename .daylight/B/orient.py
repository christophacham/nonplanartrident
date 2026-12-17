from fit import *
import trimesh as tm,cadquery as cq
for i in range(1,5):
 f=next(out.glob('0'+str(i)+' *.step'));g=cq.importers.importStep(str(f)).solids().val()
 g=g.rotate((0,0,0),(1,0,0),180 if i%2 else -45)
 b=g.BoundingBox()
 g=g.translate((-(b.xmin+b.xmax)/2,-(b.ymin+b.ymax)/2,-b.zmin))
 cq.exporters.export(g,str(f.with_suffix('.stl')),tolerance=.02,angularTolerance=.13)
 m=tm.load(f.with_suffix('.stl'));print(f.name,m.is_volume,m.extents,m.area_faces[m.triangles[:,:,2].max(1)<.001].sum(),flush=True)
