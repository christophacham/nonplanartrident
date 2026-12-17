from old import *
from shapely.geometry import Polygon
for j,zl in [(13,[62.15,63.5,64.9]),(5,[57.1,59,61.8]),(18,[48]),(19,[36.9])]:
 m=tm.load(dd/'heatcore'/f'H{j}.stl')
 for z in zl:
  print(j,z)
  for path in m.section([0,0,1],[0,0,z]).discrete:
   p=Polygon(path[:,:2]);print(' ',*np.round(p.bounds,2),round(p.area,2))
for k in [2,4,8,56]:
 g=q(k);print(k,box(g))
for k in [97,96,10,14,15]:print('ch',k,box(rd('ch'+str(k)).translate((.004,87.2707,6.44625))))
