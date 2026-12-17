from pathlib import Path
import cadquery as cq, numpy as np,io,zipfile, trimesh as tr
from collections import Counter
def bb(p):
 b=p.BoundingBox();return np.array([b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax])
def deck():return cq.Shape.importBrep('../.working-fascia/build/side50.brep').Solids()
def scan(o):
 rows=[]; planes=[]
 for f in o.Faces():
  if f.geomType()=='CYLINDER':
   cyl=f._geomAdaptor();a=cyl.Axis().Direction()
   if abs(a.Z())>.9999:
    cen=cyl.Axis().Location();rows.append([cen.X(),cen.Y(),bb(f)[4],bb(f)[5],cyl.Radius(),f.Area()])
  if f.geomType()=='PLANE' and abs(f.normalAt().z)>.99:
   for w in f.Wires():
    if len(w.Edges())==6 and all(e.geomType()=='LINE' for e in w.Edges()):
     sides=[e.Length() for e in w.Edges()]
     if np.std(sides)<.06 and 1.0<np.mean(sides)<5.4: planes.append([*bb(w),np.mean(sides)])
 return np.array(rows),np.array(planes)
if __name__=='__main__':
 z=zipfile.ZipFile(Path.home()/'Downloads/R2 V19 deck baseline.zip')
 for i,o in enumerate(deck()):
  print(i+1,o.isValid(),bb(o),o.Volume(),flush=True)
  f=next(f for f in z.namelist() if ('0'+str(i+1)+' ') in f)
  m=tr.load(io.BytesIO(z.read(f)),file_type='stl')
  print(f,m.bounds,m.volume,m.is_volume,flush=True);m.export(f'baseline{i+1}.stl')
  cyl,p=scan(o)
  print(Counter(cyl[:,4].round(3)),flush=True);print('hex',p.round(3),flush=True)
  np.savetxt('cyl%d.txt'%(i+1),cyl,fmt='%.5f')
