from frame import *
D=base()
for i in [50,56]:
 for y in range(-8,21,2):
  m=D['H'+str(i)]
  p=tm.intersections.mesh_plane(m,[0,1,0],[0,y,0]).reshape(-1,3)
  if not len(p):continue
  print(i,y,p[p[:,0].argmin()].round(1),p[p[:,2].argmax()].round(1))
for k in range(157,272):
 m=fixed0[k] if False else None
for i,n,c,b,m in hw(10):
 if 157<=i<=271 and b[0]<-321 and b[3]>-368 and b[1]<192:print(i,n.split('/')[-1],b.round(1))
