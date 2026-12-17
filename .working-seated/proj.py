from deck import *
import pickle,shapely as sh
g=pickle.load(open('obs.pkl','rb'))
for n,(v,f) in g.items():
 if not n.startswith(('01 ','02 ','03 ','04 ')):continue
 for z in [-509.6,-515.0]:
  t=tr.Trimesh(v,f)
  paths=t.section([0,0,1],[0,0,z])
  if not paths:continue
  print(n,z)
  for p in paths.discrete:
   pp=sh.Polygon(p[:,:2]).simplify(.01)
   if pp.area>6:print('  ',np.round(pp.bounds,2).tolist())
