from scan import *
from posegrid import corners
from scipy.spatial import ConvexHull
A=np.load('grid.npz');R=A['R'];B=A['B'];ang=A['ang']
boxes=np.load('boxes.npz');lo=boxes['lo'];hi=boxes['hi']
def bedcheck():
 # Bounds enclose the whole plate, heater, posts and balls over all allowed lift values.
 # At the upper travel limit the entire plate lies below a half-space given by its top face.
 # Every static body must fail an axis overlap check or be outside this half-space.
 hz=R[:,:,2]
 zmax=max(v[:,2].max()for v,f in lift[:16])
 top=(B*hz).sum(axis=1)+zmax+ang[:,3]*hz[:,2]
 tall=hull(lift[:16]); potential={}
 for i,(v,f) in fixed.items():
  full=(v,f)
  if i in (64,173):
   # filter overhead and rear faces in triangle space
   corners3=v[f];good=((corners3.max(axis=1)>lo.min(axis=0))&(corners3.min(axis=1)<hi.max(axis=0))).all(axis=1)
   print(i,'cable or hose remaining triangles',good.sum(),flush=True)
   if not good.any():continue
   v=corners3[good].reshape(-1,3)
  b=bounds(v)
  ok=((lo<=b[3:])&(hi>=b[:3])).all(axis=1)
  if not ok.any():continue
  idx=np.flatnonzero(ok)
  normal=hz[idx]
  d=((np.where(normal>0,b[:3],b[3:])*normal).sum(axis=1)-top[idx])/normal[:,2]
  idx=idx[d<.01]
  if not len(idx):continue
  # Oriented bed box extruded from low to high. Reject along local box axes.
  hv=R[idx].transpose(0,2,1)
  vv=hv@corners(b).T-(hv@B[idx,:,None])
  ends=-hv[:,:,2,None]*ang[idx,None,2:4]
  q=((vv.max(axis=2)+ends.max(axis=2)>=tall[:3]) & (vv.min(axis=2)+ends.min(axis=2)<=tall[3:])).all(axis=1)
  if not q.any():continue
  idx=idx[q]; print('oriented candidates',i,len(idx),flush=True)
  # exact triangles on the obstacle against continuous vertical sweep of local box
  body=wrap(full); plates=wrap(combined(lift[:16]))
  count=0;viol=[];tube=[]
  for j in idx:
   verts=corners(tall)@R[j].T+B[j]
   verts=np.vstack([verts+[0,0,h] for h in ang[j,2:4]])
   h=ConvexHull(verts)
   obj=wrap((verts,h.simplices))
   if hit(obj,body) or np.all((v[0]@h.equations[:,:3].T+h.equations[:,3])<=0):
    count+=1
    setz(plates,ang[j,3],B[j],R[j])
    if hit(plates,body):viol.append((j,*ang[j]))
    else:tube.append(j)
  print('swept box',i,count,'at max',len(viol),viol[:2],flush=True)
  if count:potential[i]=[tube,viol]
 pickle.dump(potential,open('critical.pkl','wb'))
def headcheck():
 # all translations of the 250x250 nominal nozzle square. Maximum allowable z lift below the head's underside tangent plane
 L=combined([bone(i)for i in range(len(mp)) if classify(i)=='head' and i!=646])
 v=L[0];v=v[v[:,2]<-120];v=v[ConvexHull(v).vertices]
 top=(B*R[:,:,2]).sum(axis=1)+max(v[:,2].max()for v,f in lift[:16])
 axis=R[:,:,2];n=axis/axis[:,2,None]
 # compute distance to plane for both saved XY and XY extremes
 xy=np.array([[-195,153.25],[-320,30.8],[-320,280.8],[-70,30.8],[-70,280.8],[-195,155.8]])
 h=np.concatenate([(v@n1.T).min(axis=0) for n1 in np.array_split(n,50)])-top/axis[:,2]
 h=h[:,None]+n[:,:2]@(xy-xy[0]).T
 np.save('headlimits',h)
 print('tool at center smallest gap',np.min(h[:,0]-ang[:,3]),ang[(h[:,0]-ang[:,3]).argmin()])
 for t,d in [(0,0),(15,330),(30,0),(30,90),(30,180),(30,270),(30,330)]:
  j=np.where((ang[:,0]==t)&(ang[:,1]==d))[0][0]
  print('head',ang[j],np.round(h[j],2))
 print('at any xy min bound per tilt')
 for t in (0,5,10,15,20,25,30):
  m=ang[:,0]==t
  print(t,round(h[m].min(),2),round((h[m,0]-ang[m,3]).min(),2))
if __name__=='__main__':headcheck();bedcheck()
