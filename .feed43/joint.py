from pathlib import Path
from flex import *
import multiprocessing as mp,time
g=globals()
code=(C/'reach3.py').read_text().replace("'hose.npy'","'../.working-cpap/hose.npy'").replace('  gg=M.T@gp','''  diff,ic=avoid.query(p)
  overlap=np.minimum(0,diff-17.3)
  energy+=260*overlap@overlap
  gp+=520*(p-avoid.data[ic])*(overlap/(diff+1e-8))[:,None]
  gg=M.T@gp''')
hvars={'avoid':None,'__name__':'calc'}
exec(code,hvars)
cvars=hvars.copy()
exec((C/'cable.py').read_text().split("if __name__")[0].replace('from evaluate import *','def normal(x):return x/np.linalg.norm(x,axis=-1,keepdims=True).clip(1e-11)').replace("'motion496.npz'","'../.working-cpap/motion496.npz'"),cvars)
exec((C/'wire3.py').read_text().split("if __name__")[0].replace('from cable import *','').replace("'bound.npy'","'../.working-cpap/bound.npy'").replace('[(headcloud,5.),','[(avoid,10.),(headcloud,5.),'),cvars)
def rerun(k):
 v=np.load('t/%s_465_0.npz'%k)
 q=v['q'];xy,h,c=state(k)
 avoid=cKDTree((W@q)[::3]); hvars['avoid']=avoid;cvars['avoid']=avoid
 t=np.load(C/'motion496.npz')['ctrl'][k].copy()
 if avoid.query(h)[0].min()<15:
  # move rear arch inwards before solving for hose and cable
  t[9:-2,1]-=np.clip((t[9:-2,1]-330)*.7,0,25)
  t=hvars['paths'](xy,t,496.37216,44.,maxit=680)
 tc,cs=cvars['run']((xy,t))
 h=bmat(len(t),701)@t;c=bmat(len(tc),701)@tc
 trial.__globals__['state']=lambda i:(xy,h,c)
 q2,s2=trial(k,465,30,0)
 trial.__globals__['state']=state
 hs=hvars['stats'](t)
 np.savez('t/%s_465_5.npz'%k,q=q2,s=s2,h=h,c=c,hs=hs,cs=cs)
 return k,s2.round(2).tolist(),hs.round(2).tolist(),cs.round(2).tolist()
if __name__=='__main__':
 with mp.Pool(3) as pool:
  for val in pool.imap(rerun,np.load('bad.npy')):print(*val,flush=True)
