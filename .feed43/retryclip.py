from improve import *
from joint import hvars,cvars
from review import state
def solve(params):
 k,shift,trial_id=params
 xy,h,c=state(k)
 if trial_id>=20:
  v=np.load('t/32_465_%s.npz'%shift)
  h,c=v['h'],v['c'];init=v['q']
 else:
  v=np.load('clips/%d_5.npz'%k);q=v['q']
  if k in (9,10,21):q=np.load('clips/%d_x%s.npz'%(k,2 if k!=10 else 6))['q']
  avoid=cKDTree((W@q)[::3]);hvars['avoid']=avoid;cvars['avoid']=avoid
  t=np.load(C/'motion496.npz')['ctrl'][k].copy()
  t[9:-2,1]-=np.clip((t[9:-2,1]-300)*.76,0,abs(shift))
  if shift<0:t[2:9,0]+=16.
  t=hvars['paths'](xy,t,496.37216,43.,maxit=670)
  tc,cs=cvars['run']((xy,t))
  h=bmat(len(t),701)@t;c=bmat(len(tc),701)@tc
  hs=hvars['stats'](t)
  if min(hs[2:])<0 or cs[2]<0 or cs[-1]>1.25:return k,trial_id,'bad hose/cable'
  init=q
 H[k+1]=fine(h,700);CC[k+1]=fine(c,700)
 local={'get':get,'base':lambda k:init,'frame':frame,'trial0':trial}
 txt=src.replace('[-375.,16.,-95.]','[-375.,16.,-116.]').replace('high[-40:-10,1]=385','high[-45:-10,1]=391').replace('R=28.5','R=27.5').replace('w2=[6,85,1130]','w2=[6,85,1400]').replace('145,260,520','230,365,650')
 exec(txt,local)
 v=local['trial'](k)
 np.savez('clips/%s_y%s.npz'%(k,trial_id),h=H[k+1],c=CC[k+1],**v)
 return k,trial_id,ratings(v).round(2).tolist(),v['s'].round(1).tolist()
if __name__=='__main__':
 jobs=[(32,t,i+20)for i,t in enumerate([120,311,5])]+[(k,shift,j) for j,shift in enumerate([0,38,-42,55,-18])for k in [32,110,99,21,9,10,43]]
 with mp.Pool(3)as pl:
  for a in pl.imap(solve,jobs):print(*a,flush=True)
