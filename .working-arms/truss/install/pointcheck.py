from scan import *
from scipy.spatial import cKDTree
def check_poses():
 grid=np.load('grid.npz')
 t,d,low,high=grid['ang'].T
 R,B,DZ=grid['R'],grid['B'],grid['DZ']
 print('poses',len(t),flush=True)
 p0=np.array([[-315,70.8,-340],[-75,70.8,-340],[-195,275.8,-340.]])
 direction=np.array([[120,85],[-120,85],[0,-120.]])
 direction/=np.linalg.norm(direction,axis=1)[:,None]
 xyz=R@p0.T+B[:,:,None];displ=xyz.transpose(0,2,1)-p0
 print('off axis',np.max(abs((displ[:,:,:2]*direction[:,::-1]*[-1,1]).sum(axis=2))))
 print('heights',np.abs(displ[:,:,2]-DZ).max())
 travel=(displ[:,:,:2]*direction).sum(axis=2)
 print('travel',travel.min(axis=0),travel.max(axis=0),'min end clear',np.minimum(23+travel,47-travel).min(axis=0),flush=True)
 # Internal clearances are independent of lift. Plate and carriages translate together.
 deck,post,balls=[wrap(combined(a))for a in (lift[:10],lift[11:16:2],lift[10:16:2])]
 movers=[wrap(combined(gr)) for gr in groups];without=[wrap(combined(gr[:1]+gr[3:]))for gr in groups]
 errors=[];mins={}
 for j,(r,b,dz) in enumerate(zip(R,B,DZ)):
  for z in [deck,post,balls]:setz(z,0,b,r)
  for k in range(3):
   for obj in [movers[k],without[k]]:setz(obj,dz[k])
   for n,ex,op in [('plate',deck,movers[k]),('post',post,movers[k]),('ball',balls,without[k])]:
    if hit(ex,op):errors.append((n,k,t[j],d[j]))
    if (t[j] in (0,15,30) and d[j]%5==0) or (t[j]>=29 and d[j]%1==0):
     mins[n,k]=min(mins.get((n,k),(1e4,)),(distance(ex,op),t[j],d[j]))
  if j%1800==0:print('internal',j,len(errors),errors[:2],flush=True)
 print('internal results',len(errors),errors[:4],mins,flush=True)
 np.save('travels',travel)
check_poses()
