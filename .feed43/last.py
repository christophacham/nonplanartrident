from joint import *
from review import head,evals,score
def finaltry(pair):
 k,sh=pair
 xy,h,c=state(k)
 Aplus=np.array([-201.,363.,-69.])
 path=np.vstack([A+V*4,Aplus,[-217-sh*.1,342,-84],[-242,345,-86]])
 avoid=cKDTree(fine(path,130));hvars['avoid']=avoid;cvars['avoid']=avoid
 t=np.load(C/'motion496.npz')['ctrl'][k].copy();t[9:-2,1]-=np.clip((t[9:-2,1]-300)*.76,0,sh)
 t=hvars['paths'](xy,t,496.37216,43.,maxit=720)
 tc,cs=cvars['run']((xy,t))
 h=bmat(len(t),701)@t;c=bmat(len(tc),701)@tc
 hs=hvars['stats'](t)
 local={'state':lambda i:(xy,h,c),'__name__':'aux'}
 exec(open('flex.py').read().split("def trial")[0]+'def trial'+open('flex.py').read().split('def trial')[1].replace('xy,h,c=state(k)','xy,h,c=given').replace('def fun(t,j):','''def fun(t,j):''').replace('  # Crossbow','''  v0=p-np.minimum(base+[32,62,157],np.maximum(base+[-32,10,87],p));d0=np.sqrt((v0*v0).sum(1)+1e-8)
  delta=np.minimum(d0-5,0);delta[:17]=0
  e+=w2*delta@delta;gp+=2*w2*v0*(delta/d0)[:,None]
  # Crossbow''').replace('[-254,343,-88],[-212,356,-79]','[-251,354,-83],[-206,357,-76]'),local)
 local['given']=(xy,h,c)
 for mode in [0,1,2,3,4]:
  q,s=local['trial'](k,465,30,mode)
  g=evals(k,q,H)
  print(k,sh,mode,s.round(2).tolist(),round(g,3),hs[:3].round(2).tolist(),cs.round(2).tolist(),flush=True)
  if g>.65 and score(s)>0 and cs[2]>0:
   np.savez('t/%s_465_%s.npz'%(k,10+sh*5+mode),q=q,s=s,h=h,c=c,hs=hs,cs=cs)
   break
if __name__=='__main__':
 H=head()
 with mp.Pool(3) as pool:pool.map(finaltry,[(i,sh) for sh in [22,46,60]for i in [32,112]])
