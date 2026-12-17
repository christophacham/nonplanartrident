from body2 import *
from examine import getParts
def cap(k):
 p=prof(k);entry=socket(100.1,104,.85)
 x,y,z,w,b,h,v=p[0]
 b0=poly(x,y,z,w+1.25,b+1.25,h+.34,v)
 a=np.array([sin(radians(v)),0,cos(radians(v))])
 plug=loft([b0-.55*a,b0+.48*a])
 g=read(home/('side'+k))
 res=g.fuse(entry,plug,tol=1e-5)
 print('Air cavity after capping',k,res.isValid(),len(res.Solids()),len(res.Shells()),[round(cq.Solid.makeSolid(sh).Volume(),1) for sh in res.Shells()],flush=True)
def check(k):
 a=read(home/('side'+k))
 mm=cmake()
 for sign in [-1,1]:
  v=mirror(a,sign)
  test(v,mm,1)
  m=mesh(v)
  print('shape',sign,m.volume,m.euler_number,m.is_volume,flush=True)
  p=m.vertices
  print('cone',np.degrees(np.arctan2(p[:,2]+.64,np.linalg.norm(p[:,:2],axis=1)-.75)).min(),flush=True)
if __name__=='__main__':
 for k in sys.argv[1:]:
  cap(k);check(k)
