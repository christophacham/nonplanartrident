from fit import *
from base import bounds
from pathlib import Path
import csv
M=np.load('../.working-bed-frame/frames.npz')
R,O,H=(M[k] for k in ['R','O','hh'])
ref=np.genfromtxt(root/'Four-wall truss arms/Bed travel.csv',delimiter=',',skip_header=1)
objs=list(parts())
w=tm.util.concatenate([mesh(g) for n,g,c in objs])
mw=wrap(w)
# Broad envelope rejection using the convex hull of the assembly.
h=wrap(w.convex_hull)
asd={n:[] for n in ['fl','fr','rear']}
stat=[]
for n,c,v,f in scene():
 if n in asd:asd[n].append(tm.Trimesh(v,f,process=False))
 elif n!='plate':
  t=v[f];q=(t.max(1)>[-305,110,-521]).all(1)&(t.min(1)<[-27,400,-98]).all(1)
  if q.any():
   g=tm.Trimesh(v,f[q],process=False);g.remove_unreferenced_vertices();stat.append(g)
fixed=wrap(tm.util.concatenate(stat))
arms=[wrap(tm.util.concatenate(asd[n]))for n in asd]
def pose(g,r,o):
 g.setTransform(fcl.Transform(np.ascontiguousarray(r),np.array(o)))
def gap(a,b):
 return fcl.distance(a,b,fcl.DistanceRequest(),fcl.DistanceResult())
z=[]
for i,(r,o,d) in enumerate(zip(R,O,H)):
 pose(h,r,o-[0,0,d[2]])
 z.append(gap(h,arms[2]))
print('convex hull to rear arm',min(z),ref[np.argmin(z),:2],flush=True)
s=[]
for i,(r,o,d) in enumerate(zip(R,O,H)):
 a,b=ref[i,:2]
 if a%5 or b%15:continue
 row=[a,b]
 for j,arm in enumerate(arms):
  pose(mw,r,o-[0,0,d[j]]);row.append(gap(mw,arm))
 for l in [ref[i,2],0,ref[i,3]]:
  pose(mw,r,o+[0,0,l]);row.append(gap(mw,fixed))
 s.append(row)
print('145 + extrema',np.min(s,0),flush=True)
np.savetxt('sweep.csv',s,delimiter=',',fmt='%.3f',header='Tilt,Heading,Front left,Front right,Rear,Frame low,Frame centre,Frame high',comments='')
for y in centers:
 g=slab(2.45,21.05,y-9.4,y+9.4,2.3,10.7)
 print('fit gap',g.distance(holder()))
