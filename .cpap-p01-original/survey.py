from setup import *
for k in [1,34,40]:
 q=read(old/f'hot18/stock{k}'); print(k,bounds(q));cyls(q,1.3,2.6)
for i in [3,7]:
 print('Fan',i)
 for f in read(f'31_{i}').Faces():
  if f.geomType()=='PLANE' and f.Area()>70:print(round(f.Area()), bounds(f), np.round(f.normalAt().toTuple(),2))
for j in (33,34):
 m=tm.load(next((root/'outputs/R2 250').glob(f'{j} *.stl')));m.apply_translation(-origin);print(j,m.bounds)
 m.export(f'duct{j}.stl')
 for a in m.facets[np.argmax(m.facets_area)][:1]:print(m.face_normals[a])
 for ix in m.facets_area.argsort()[-13:][::-1]:
  pts=m.triangles[m.facets[ix]].reshape((-1,3));print(round(m.facets_area[ix]), np.r_[pts.min(0),pts.max(0)].round(2))
