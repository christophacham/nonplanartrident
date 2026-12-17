from match import *
from qual2 import ratings
from functools import partial
def alter(arg):
 k,dz,mshift,idx=arg
 m=np.load('clips/%s_5.npz'%k);q=m['q'];s=np.arange(26)
 q[4:22]+=np.array(dz)*np.exp(-((s[4:22,None]-12)/4)**2)
 local={'get':get,'base':lambda k:q,'frame':frame,'trial0':trial}
 txt=src.replace('[-375.,16.,-95.]','[-375.,16.,-117.]').replace('high[-40:-10,1]=385','high[-45:-10,1]=391').replace('R=28.5','R=27.5').replace('w2=[6,85,1130]','w2=[4,66,1350]').replace('145,260,520','180,320,590').replace('seed=(stations+','seed=('+str(mshift)+'+stations+')
 exec(txt,local)
 v=local['trial'](k)
 v['index']=idx
 np.savez('clips/%s_x%s.npz'%(k,idx),**v)
 return k,idx,ratings(v).round(2).tolist(),v['s'].round(1).tolist()
if __name__=='__main__':
 jobs=[(k,a,b,j)for j,(a,b) in enumerate([([0,4,20],-15),([0,16,13],-14),([0,-5,-27],-9),([20,5,21],-5),([-25,5,24],-5),([0,0,18],18),([15,0,-15],10)]) for k in [9,10,21,32,43,99,110]]
 with mp.Pool(3)as pl:
  for a in pl.imap(alter,jobs):print(*a,flush=True)
