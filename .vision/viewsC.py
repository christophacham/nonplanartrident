from comparec import *
from scipy.spatial.transform import Rotation
import itertools
def ccam(x,z):
 p=np.array([x,381,z],float);f=unit(np.array([-195,155.8,-207])-p);return (p+f*4.38,p+f*220,96)
lst=[cc[2]]+[ccam(x,z)for x in [-245,-250,-255,-260,-265,-270,-122]for z in [-187,-192,-196,-200]]
def look(cams):
 out=[]
 for cam in cams:
  p,R,F=project(*cam);out.append((p,R,F))
 return out
if __name__=='__main__':
 g=np.mgrid[-125:126:5,-125:126:5].T.reshape(-1,2)
 uv=np.c_[g,np.zeros(len(g))]
 planes=[uv+[-195,155.8,z]for z in [-213.35,-320,-286]]
 old=[np.load('internalresults.npz')['m'],*np.load('insidecases.npz')['mask'].transpose(1,0,2,3)[-2:]]
 v,f=D['fixed'];bedcolors=['788C9B','AAB8C3','242E38','79452C','1CB6AB','5A6874','15B5AE','354352','CE1327','929FA8']
 keep=~np.isin(np.rint(255*v[:,6:]).astype(int)@[65536,256,1],[int(i,16)for i in bedcolors]);bare=tri(v,f[keep[f[:,0]]])
 rays=look(lst)
 P=[];V=[];ok=[]
 for j,Q in enumerate(planes):
  for p,R,F in rays:
   vec=Q-p;view=vec@R.T
   ins=np.all(abs(view[:,:2])<view[:,2:]*F,axis=1)
   if j==2:
    t=np.array([([-225,125.8,-286.001]-p)/vec,([-165,185.8,-206]-p)/vec]);ins&=np.minimum(t.max(0).min(1),1)<np.maximum(t.min(0).max(1),0)
   P.append(np.broadcast_to(p,Q.shape));V.append(vec);ok.append(ins)
 P=np.vstack(P);V=np.vstack(V);ns=len(lst)
 def hit(sc,shift=0):
  return (cast(sc,P-shift,V)['tfar']>.99999).reshape(3,ns,-1)
 fixed=hit(bare)&hit(static['kit'])&np.array(ok).reshape(3,ns,-1);fixed[0]&=hit(static['fixed'])[0]
 res=[];bc={};tips=[]
 for xy in poses:
  d=np.r_[xy-[125,122.451],0]
  if xy[1] not in bc:bc[xy[1]]=hit(static['beam'],[0,d[1],0])
  mob=tri(*mobile(xy))
  res.append(fixed&bc[xy[1]]&hit(static['head'],d)&hit(mob))
  # sample just below nozzle tip, test central spot and ring 1 mm around it
  pts=np.array([[-195.004,153.251,-205.7]+d+[dx,dy,0] for dx,dy in [(0,0),(0,1),(0,-1),(1,0),(-1,0)]])
  p0=np.repeat([p for p,R,F in rays],len(pts),axis=0);dirs=np.tile(pts,(ns,1))-p0
  ok0=np.array([np.all(abs(((pts-p)@R.T)[:,:2])<((pts-p)@R.T)[:,2:]*F,axis=1)for p,R,F in rays])
  for sc,shift in [(static['fixed'],0),(static['kit'],0),(static['head'],d),(static['beam'],[0,d[1],0]),(mob,0)]:
   ok0&=(cast(sc,p0-shift,dirs)['tfar']>.99999).reshape(ns,-1)
  tips.append(ok0)
 a=np.asarray(res);tips=np.array(tips)
 np.savez('copt.npz',m=a,t=tips)
 for i,cam in enumerate(lst):
  s=[]
  for j,prev in enumerate(old):
   sel=np.max(abs(g),1)>30 if j==2 else np.ones(len(g),bool)
   m=prev[:,[0,1,3,4,5]].any(1)|a[:,j,i]
   s.extend([int((~m[:,sel]).sum()),round(m[:,sel].mean(1).min()*100,2)])
  print(i,cam[0].round(1),round(100*a[:,0,i].mean(),1),tips[:,i,0].sum(),tips[:,i].all(1).sum(),s,flush=True)
