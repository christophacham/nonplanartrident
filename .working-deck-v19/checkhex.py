from survey import *
from hardwarecheck import src
from shapely import polygons,union_all
def pull(m):
 hs=[]
 for j in m.facets:
  if len(j)<4 or m.area_faces[j].sum()<10:continue
  n=m.face_normals[j[0]];r=np.argmax(abs(n));ss=np.delete(m.triangles[j],r,axis=2)
  p=union_all(polygons(ss))
  for q in p.geoms if hasattr(p,'geoms') else [p]:
   if q.geom_type!='Polygon':continue
   for ring in q.interiors:
    coords=np.asarray(ring.simplify(.004).coords)
    if len(coords)!=7:continue
    l=np.linalg.norm(np.diff(coords,axis=0),axis=1)
    if l.std()<.06 and 2<l.mean()<6:hs.append((r,round(m.triangles[j[0],0,r],3),np.round(ring.bounds,2),round(l.mean(),3)))
 return hs
if __name__=='__main__':
 for i in range(1,5):
  m=tr.load('baseline%d.stl'%i);print(i,pull(m),flush=True)
 z=zipfile.ZipFile(Path.home()/'Downloads/R2 direct 6020 hardware.zip')
 for name in z.namelist():
  m=tr.load(io.BytesIO(z.read(name)),file_type='stl')
  if m.bounds[1,2]<-515: continue
  if max(m.extents)<10 and sorted(m.extents)[1]>=4:print(name,m.bounds.round(1).flatten(),flush=True)
  if (m.bounds[1,2]>-512 and min(m.extents)>1.5):
   k=pull(m)
   if k:print(name,k[:4],flush=True)
