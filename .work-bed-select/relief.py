from build import *
def relief(g):
 # Carry the existing lip clearance up to the open end for the higher R2 saddle.
 tool=cq.Workplane('XY',origin=(-242.6,373,-246)).box(13,10,68,centered=False).edges('|Z').fillet(1.6).val()
 g=g.cut(tool).clean()
 assert g.isValid() and len(g.Solids())==1
 return g.Solids()[0]
from verify import cm
parts=[q for q in moving() if q[0] in ('sad','bolt0','tube0','bolt1','tube1','h183','h28','s37','s38','s36')]
housing=[(k,n,relief(g) if k=='h232' else g,c)for k,n,g,c in housing]
x=cm(housing);y=cm(parts);gaps=[]
for z in np.arange(-175,10.1,.5):
 T=np.eye(4);T[2,3]=z
 for k,*_ in parts:y.set_transform(k,T)
 gap,pair=x.min_distance_other(y,return_names=True);gaps.append((gap,z,pair))
print('improved',min(gaps),max(gaps))
