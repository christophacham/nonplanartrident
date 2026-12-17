from pathlib import Path
import cadquery as cq
root=Path('../../../outputs/R2 250')
def bounds(f):
 b=f.BoundingBox()
 return tuple(round(k,5) for k in (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax))
def geom(num):
 return cq.importers.importStep(str(next(root.glob(num+'*.step')))).val().Solids()
if __name__=='__main__':
 for num in ['32','40','R2 balanced']:
  for i,s in enumerate(geom(num)):
   print(num,i,round(s.Volume(),2),bounds(s),len(s.Faces()))
   if i<2:
    for f in sorted(s.Faces(),key=lambda f:f.Area(),reverse=True)[:10]:
     print(round(f.Area(),2),f.geomType(),len(f.innerWires()),bounds(f))
