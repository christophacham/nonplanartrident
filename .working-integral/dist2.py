from info import *
from skin import *
for k in ['H5','H8','H6','H2']:
 m=d[k]
 print(k)
 for i in m.facets_area.argsort()[-9:]:
  if abs(m.face_normals[m.facets[i][0]][1])>.98:print(m.triangles[m.facets[i]].reshape(-1,3).min(0),m.triangles[m.facets[i]].reshape(-1,3).max(0))
for k in ['H4','H34','H35','H56','C0','H26']:
 m=d[k]
 print(k)
 for i in m.facets_area.argsort()[-16:]:
  p=m.triangles[m.facets[i]].reshape(-1,3)
  if p[:,0].max()>14 and abs(m.face_normals[m.facets[i][0]][1])+abs(m.face_normals[m.facets[i][0]][0])>.9:print(p.min(0).round(2),p.max(0).round(2))
