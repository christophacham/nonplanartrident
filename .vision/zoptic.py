from insview import *
import insview
from zem import axes as frame,xyz,out
insview.rec=[r for r in rec if r[0].startswith('L')]+pickle.load(open('zem.pkl','rb'))
D['kit']=fitmesh();ray.static['kit']=tri(*D['kit'])
def focals(fov):
 return [(p,p-R[:,2]*200,fov)for p,R in [frame(k) for k in xyz]]
if __name__=='__main__':
 levels=np.array([65,70,75,77,80,85,90,96])
 grid=np.mgrid[0:251:5,0:251:5].T.reshape(-1,2)
 Q=np.c_[grid+[-320,30.8],np.full(len(grid),-213.35)]
 opt=[project(*cam)for cam in focals(90)]
 P=np.repeat([o for o,r,f in opt],len(Q),axis=0);V=np.tile(Q,(3,1))-P
 def h(sc,d=0):return (cast(sc,P-d,V)['tfar']>.99999).reshape(3,-1)
 def angle(q,p,r):
  v=(q-p)@r.T
  return np.degrees(np.arctan(np.max(abs(v[:,:2])*[1.,16/9],axis=1)/v[:,2]))*2
 C=h(static['fixed'])&h(static['kit']);T=np.array([angle(Q,p,r)for p,r,f in opt])
 seen=[];angs=[];tips=[];bounded={}
 for xy in poses:
  d=np.r_[xy-[125,122.451],0];by=[0,d[1],0]
  moving=tri(*mobile(xy))
  if xy[1]not in bounded:bounded[xy[1]]=h(static['beam'],by)
  seen.append(C&bounded[xy[1]]&h(static['head'],d)&h(moving))
  tip=np.array([-195.004,153.251,-205.7])+d;orig=np.array([p for p,r,f in opt]);dr=tip-orig
  mask=np.ones(3,bool)
  for sc,shift in [(static['fixed'],0),(static['kit'],0),(static['beam'],by),(static['head'],d),(moving,0)]:
   mask&=cast(sc,orig-shift,dr)['tfar']>.99999
  tips.append(mask);angs.append([angle(tip[None,:],p,r)[0] for p,r,f in opt])
 with open(out/'Lens checks.csv','w')as file:
  w=csv.writer(file);w.writerow(['Assumed horizontal degrees','C tip','E tip','F tip','Any tip','Two or more tip','Worst level grid %','Mean level grid %'])
  for level in levels:
   t=(np.array(angs)<=level)&np.array(tips)
   s=np.mean((np.array(seen)&(T<=level)).any(1),1)
   row=[level,*t.sum(0),t.any(1).sum(),(t.sum(1)>1).sum(),round(s.min()*100,3),round(s.mean()*100,3)]
   print(row,flush=True);w.writerow(row)
 with open(out/'Focus.csv','w')as file:
  w=csv.writer(file);w.writerow(['Station','Lens X','Lens Y','Lens Z','Angle from +Y towards +X','Down degrees','Closest mm','Centre mm','Farthest mm','Horizontal FOV needed for all tip projections'])
  for k,(p,r,f) in zip(xyz,opt):
   target=Q.copy();target[:,2]=-205.7
   d=norm(target-p,axis=1)
   row=[k,*p,*xyz[k][1:],round(d.min(),1),round(d[1300],1),round(d.max(),1),round(angle(target,p,r).max(),2)]
   print(row);w.writerow(row)
