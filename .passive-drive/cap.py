from workspace import *
for nm,g in S.H.items():
 m=g.copy().apply_translation(delta);a,b=m.bounds
 if a[0]<57 and a[1]<35 and b[2]>85 and a[2]<108:print(nm,np.round(m.bounds.ravel(),2))
g=head["H35"]
for z in (92,93.9):
 a=g.section([0,0,1],[0,0,z])
 from shapely.geometry import box,LineString
 for p in a.discrete:
  l=LineString(p[:,:2]).intersection(box(30,0,63,39))
  if not l.is_empty: print(str(l.simplify(.08))[:470])
