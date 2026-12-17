from hardware import *
import itertools
revised()
ass=makecables();h=hw();ass+= [t[0] for t in h]
def limits(a):
 b=a.BoundingBox();return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
B=np.array([limits(o) for _,o,*_ in ass])
pairs=[]
for i,(name,s,col,grp) in enumerate(ass):
 for j in np.nonzero(np.all((B[i,1]-B[:,0])>0,axis=1)&np.all(B[:,1]>B[i,0],axis=1))[0]:
  if j<=i:continue
  n,t,_,gr=ass[j]
  if s.distance(t)>.003:continue
  v=sum(abs(z.Volume())for z in s.intersect(t).Solids())
  if v>.00005:print(name.split()[0],n.split()[0],round(v,3),flush=True);pairs.append((i,j))
print('pair conflicts',len(pairs))
