from screens import *
from pathlib import Path
# Compare the untouched connector zone on both sides of the CAD operation.
def surface(name):
 m=tr.load(name+'.stl')
 pts,ix=tr.sample.sample_surface(m,12000,seed=555)
 return pts[(pts[:,0]<-37.5)&(pts[:,0]>-352.5)]
for a,b in [('portrear','endsRev'),('endsRev','portrear')]:
 ds=tr.proximity.closest_point(tr.load(b+'.stl'),surface(a))[1]
 print('connector/vent zone distances',a,np.quantile(ds,[.5,.99,1]),flush=True)
for i in [2,3]:
 p=tr.load(f'tidySide{i}.stl')
 print(i,p.bounds,p.is_volume)
 for j in [0,1,2]:
  print('clamp',i,j,tr.load(f'clamp{i}{j}.stl').is_volume)
