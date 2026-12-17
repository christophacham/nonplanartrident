from hardwarecheck import *
import shapely as sh
def panels():
 for n in [54,55,56]:
  if n!=56:
   f=next(Path('../outputs/R2 250').glob(str(n)+' *.stl'));m=tr.load(f);print(f,m.bounds,len(m.faces),flush=True)
   for j in m.facets:
    if len(j)<3 or m.area_faces[j].sum()<15:continue
    a=m.face_normals[j[0]];u=np.argmax(abs(a));tri=np.delete(m.triangles[j],u,axis=2)
    s=sh.union_all(sh.polygons(tri))
    for p in sh.get_parts(s):
     if p.geom_type!='Polygon':continue
     for q in p.interiors:
      e=q.simplify(.007)
      if len(e.coords)!=7:continue
      ds=np.linalg.norm(np.diff(e.coords,axis=0),axis=1)
      if ds.std()<.05 and 2<ds.mean()<6:print('nut',n,q.bounds,ds.mean())
  else:
   obj=cq.importers.importStep(str(next(Path('../outputs/R2 250').glob('56 *.step')))).val()
   for p in obj.Solids():
    print('56',bb(p),scan(p)[1])
if __name__=='__main__':panels()
