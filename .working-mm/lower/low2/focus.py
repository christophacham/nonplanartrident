from geo import *
from scipy.optimize import brentq
d=pickle.load(open('../../../.working-wire-motion/newhead.pkl','rb'))
h=tm.util.concatenate([tm.Trimesh(*v,process=False)for k,v in d.items() if k not in ['31_57'] and v[0][:,2].min()<7])
h.update_faces(h.triangles.min((1))[:,2]<6);h.remove_unreferenced_vertices()
def contact(x,y,z):
 a=np.array([x,y,-.6398-z])
 p,r,j=tm.proximity.closest_point(h,a[None]);return r[0]-5,p[0]+[0,0,.6398]
for z in [0,4.35,5.0]:
 print('above equator',z,end=' ')
 for x,y in [(0,1),(0,-1),(1,0),(-1,0)]:
  if z==5.: print(contact(0,0,z));break
  r=brentq(lambda s:contact(x*s,y*s,z)[0],0,25)
  print(round(r,3),round(contact(x*r,y*r,z)[1][2],3),end=' | ')
 print()
