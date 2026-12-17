from geom import *
import shapely as s
for k in ['01 Controller and BLDC.stl','02 Power.stl','04 Rear corner.stl']:
 a=get(k); print(k)
 for z in [-501,-505]:
  sect=a.section([0,0,1],[0,0,z])
  if not sect: continue
  for p in sect.discrete:
   f=s.Polygon(p[:,:2]); sim=f.simplify(.35)
   if f.area>2000:print(z,np.array(sim.exterior.coords).round(1).tolist()[:80])
   elif f.area>52: print('opening',z, f.area, np.round(f.bounds,2))
for k in db:
 v,_=db[k];lo=v.min(0);hi=v.max(0)
 if hi[2]< -504 or lo[2]>-499:continue
 if max(hi-lo)>30 or hi[1]>345:print(k[:38], np.round(np.r_[lo,hi],1))
