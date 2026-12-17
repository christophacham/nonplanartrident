from studyview import *
n=181
# Dense 181x181 area check, with two head locations. Empty build area and a centred 100x100 top at nozzle height
XY=[(125,125),(25,245),(225,245)]
g=((np.arange(n)+.5)/n-.5)*100
a,b=np.meshgrid(g,g[::-1])
top=np.c_[a.ravel()-195,b.ravel()+155.8,a.ravel()*0-205.65]
# Height where top of a 100mm block lies at the nominal layer plane
q=np.stack([points(A[j],n) for j in [0,1,4,8]]+[top])
for i in [0,1,2,3,4,6]:
 c=campos[i];p=np.broadcast_to(c,(q.size//3,3));d=q.reshape(-1,3)-p;proj=d@Rays[i].T
 inside=np.all(abs(proj[:,:2])<=proj[:,2:3]*F,axis=1)
 base=inside&~hits(fixed,p,d)
 m=lambda f:np.round(f.reshape(len(q),n*n).mean(-1)*100,2)
 print(camnames[i],'fov',m(inside),'still',m(base))
 for x,y in XY:
  s=np.array([x-125,y-122.451,0]);gantry=base&~hits(beam,p,d,s*[0,1,0])
  h=gantry&~hits(air,p,d,s)
  u=tri(*mobile(np.array([x,y])));vis=h&~hits(u,p,d)
  if x==y:
   dualvis=gantry&~hits(dual,p,d,s)&~hits(harness,p,d)&~hits(lamps,p,d)
   print('dual',m(dualvis),'beam',m(gantry),'air without hose',m(h))
  print(x,y,m(vis),flush=True)
