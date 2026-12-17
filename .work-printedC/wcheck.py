from clips import *
from fit import S,tools
from scipy.spatial import cKDTree
import pickle
f={}
skip=set()
for k in [10,20,40,41,50,51,52,56]:
 for i,n,c,b,m in S.hw(k):
  if b[0]>-320 or b[4]<-15 or b[2]>-19:continue
  if k==10 and (157<=i<=271 or 287<=i<=292 or 334<=i<=346 or i in skip):continue
  f[str(k)+'/'+str(i)]=m
mgr=S.cm(f)
t=list(tools())
q=harness()
for j,(label,g,c) in enumerate(q):
 v=mesh(g);d,n=mgr.min_distance_single(v,return_name=True)
 print(j,label,round(d,4),n,mgr.in_collision_single(v,return_names=True),g.isValid(),flush=True)
 if j: print('wire',v.is_volume,round(q[0][1].distance(g),4),flush=True)
 if not j:
  pts=np.concatenate([v.vertices,v.triangles_center])
  mp,r=tucked();print(r)
  for nm,rad,tree in t:
   dist,ids=tree.query(pts);l=dist.argmin();print(nm,dist[l]-rad,pts[l],flush=True)
print('clip volume',clip().Volume(),bounds(clip()))
