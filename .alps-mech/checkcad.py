from cartridge import *
from itertools import combinations
from multiprocessing import get_context
import time
def overlap(pair):
 i,j=pair
 ni,a=solids[i];nj,b=solids[j]
 try:
  ov=a.intersect(b).Volume()
  if abs(ov)>1e-5:print('OVERLAP',ni,nj,'%.6f'%ov,flush=True)
  return [ni,nj,ov]
 except Exception as e: print('ERROR',ni,nj,str(e));return [ni,nj,None]
def bounds(q): 
 b=q.BoundingBox()
 return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
def check(p):
 global solids
 solids=[]
 for k,g in p.items():
  for i,(n,c,b) in enumerate(g.cad):
   solids.append((n+' #'+str(i),b))
   if not b.isValid() or len(b.Solids())!=1:print('INVALID',n,i,len(b.Solids()),flush=True)
 boxes=np.asarray([bounds(b) for n,b in solids])
 pairs=[(i,j) for i,j in combinations(range(len(solids)),2) if j>=20 and min(np.minimum(boxes[i,1],boxes[j,1])-np.maximum(boxes[i,0],boxes[j,0]))>.00003]
 print('pairs',len(pairs),flush=True)
 items=[overlap(i) for i in pairs]
 json.dump(items,open('clashes.json','w'))
if __name__=='__main__':
 t=time.time();p=parts2()
 print('prep',time.time()-t,flush=True)
 check(p)
 print('end',time.time()-t,flush=True)
