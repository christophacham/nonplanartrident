from plan import *
from frame import plate as mech,rails
import cadquery as cq
from scipy.spatial import cKDTree
def clear(n,body):
 for k,g,_ in hardware:
  a,b=base.bounds(body);c,d=base.bounds(g)
  if (a>=d-.0001).any()or(b<=c+.0001).any():continue
  v=base.overlap(g,body)
  if v>.0003:print('contact',k,n,round(v,4))
hardware=mech()+list(rails())
a=plate[4][2]
opts=[((-196.358,259.3,-289.6),(-197.35,259.3,-291.16)),((-196.358,259.3,-289.55),(-197.9,259.3,-291.0)),((-196.358,259.35,-289.62),(-198.35,259.3,-291.25)),((-196.358,259.4,-289.8),(-197.65,259.4,-291.18))]
for j,opt in enumerate(opts):
 a[1:3]=list(opt)
 print(j,controls(a)[1:3],flush=True)
 if j==0:
  old=[(k,r,cKDTree(bendSamples(p,r)))for i,(k,r,p)in enumerate(plate) if i!=4]
 w=bendSamples(a,.6)
 print(min((d.query(w)[0].min()-.6-r,k)for k,r,d in old))
 clear('sensor',base.tube(a,.6))
a[1:3]=list(opts[2])
write()
