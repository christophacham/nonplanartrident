from check import *
from scipy.spatial import ConvexHull
q=np.genfromtxt(out/'Sampled cable path.csv',delimiter=',',skip_header=1)
s=[]
for n,c,v,f in scene():
 if n in ['plate','rear','fl','fr']:continue
 pts=v[f];sel=(pts.max(1)>[-390,156,-570]).all(1)&(pts.min(1)<[-110,405,-101]).all(1)
 if sel.any():
  m=tm.Trimesh(v,f[sel],process=False);m.remove_unreferenced_vertices();s.append(m)
for j,g in enumerate(cq.importers.importStep(str(ROOT/'Inside bed cable cover/Source/22 Inside bed cable cover.step')).val().Solids()):
 if j not in [4,23,24]:s.append(mesh(g))
msh=tm.util.concatenate(s)
hull=tm.util.concatenate([mesh(g)for _,g,_ in cad()[:22]]).convex_hull
a=wrap(hull);c=wrap(msh)
ds2=[]
for i,l in enumerate(q):
 for h in (l[2],l[3]):
  r,o,x=placed(*l[:2],h)
  a.setTransform(fcl.Transform(np.ascontiguousarray(r),o));d,p=dist(a,c)
  ds2.append((d,i,l[0],l[1],h,p))
print('nearest',sorted(ds2,key=lambda p:p[0])[:5],flush=True)
