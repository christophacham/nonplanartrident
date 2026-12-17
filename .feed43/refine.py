from joint import *
from review import head,evals,score
def ref(i):
 k,mode=i
 v=np.load('t/%s_465_5.npz'%k)
 xy,h,c=state(k)
 h,c=v['h'],v['c']
 trial.__globals__['state']=lambda i:(xy,h,c)
 q,s=trial(k,465,30,mode)
 trial.__globals__['state']=state
 g=evals(k,q,H)
 print(k,mode,s.round(2),round(g,3),flush=True)
 if g>.6 and score(s)>0:np.savez('t/%s_465_%s.npz'%(k,6+mode),q=q,s=s,h=h,c=c,hs=v['hs'],cs=v['cs'])
if __name__=='__main__':
 H=head()
 with mp.Pool(3) as pool: pool.map(ref,[(k,m)for k in np.load('bad.npy') for m in [1,2,3,4]])
