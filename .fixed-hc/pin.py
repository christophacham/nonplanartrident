from screen import *
c,h=pickle.load(open('check.p','rb'))
for id in ['c96','c97',4,56,100,101]:
 m=c.get(id,h.get(id));print(id)
 for x,z in [(16.2,64.81),(16.135,71.057),(16.135,19.445),(16.22,13.179)]:
  for xi,zi in [(x+3.45,z),(x-3.45,z),(x,z-3.35),(x,z+3.35)]:
   v=tm.intersections.mesh_plane(m,[0,0,1],[0,0,zi])
   v=v[(v[:,:,0].min(1)<xi)&(v[:,:,0].max(1)>xi)]
   pts=sorted(round(float(a[1]+(b[1]-a[1])*(xi-a[0])/(b[0]-a[0])),3)for a,b in v)
   if len(pts):print(round(xi,2),round(zi,2),pts)
