from flushside import *
from sidehardware import sethw
def run(i):
 n='inset2B' if i==2 else 'inset3'
 m=tr.load(n+'.stl')
 s=1 if i==2 else -1;x=m.bounds[int(i==2),0]
 print('limit',x,'vol',m.volume,'depth',m.extents[0],flush=True)
 for a in [132.5,182.5,207.5,257.5]:
  for b in [-526.9218,-576.9218]:
   y=a+(.375 if i==3 else 0)
   hits=m.ray.intersects_location(np.array([[x+s*2,y+2.68,b],[x+s*2,y,b]]),np.array([[-s,0,0],[-s,0,0]]),multiple_hits=True)
   q,ix,j=hits
   assert not any(ix==1),'blocked'
   d=np.sort((x-q[:,0])*s)
   print(i,y,b,d.round(3))
   assert np.allclose(d[:2],[0,2.4 if i==2 else 1.8],atol=.005)
if __name__=='__main__':run(int(sys.argv[1]))
