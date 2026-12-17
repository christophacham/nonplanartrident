from reach2 import *
import multiprocessing as mp
from time import time
def worker(q):
 xy,L,R,kind=q
 seed=orig.copy()
 if kind=='high':
  seed[5:12,1]-=100
 if kind=='low':
  seed[4:10,2]-=48
  seed[8:11,1]-=60
 if kind=='right':
  seed[3:9,0]+=118;seed[4:10,1]-=70;seed[6:11,2]-=32
 p=paths(xy,seed,L,R,maxit=570)
 return xy,p,stats(p)
def score(s,L):
 return min(s[1],30+s[2]*3,32+s[3]*2,32+s[4]*2,32+s[5]*2,40-abs(s[0]-L)*3)
if __name__=='__main__':
 t0=time()
 with mp.Pool(5) as pl:
  for L in [496.37216,461,531]:
   xs=np.linspace(-125,125,11);ys=np.linspace(-125,125,11)+2.549
   if L!=496.37216:xs=xs[::2];ys=ys[::2]
   jobs=[((x,y),L,39,'normal') for x in xs for y in ys]
   d={xy:(p,s) for xy,p,s in pl.map(worker,jobs,chunksize=2)}
   for name in ['low','high','right']:
    todo=[(xy,L,39,name) for xy,(p,s) in d.items() if score(s,L)<36]
    print(L,name,len(todo),round(time()-t0,1),flush=True)
    for xy,p,s in pl.map(worker,todo,chunksize=1):
     if score(s,L)>score(d[xy][1],L):d[xy]=(p,s)
   np.savez('loop%d.npz'%int(L),xy=list(d),ctrl=[z[0] for z in d.values()],stat=[z[1] for z in d.values()])
   print('score',L,np.array([s for p,s in d.values()]).min(0),flush=True)
