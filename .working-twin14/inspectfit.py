from mechanism import *
import sys
sys.path.insert(0,str(folder.parent/'.working-dock'))
import screen as S
from trimesh.transformations import translation_matrix as T
def mgr(d):
 return S.cm(d)
def geos(u,sp=False):return [mesh(g).apply_translation(offset) for n,g,c in pose(u,sp)]
def catd(ms):return tm.util.concatenate(ms)
H=S.H.copy()
for k in ['H50']:H.pop(k)
body=mgr({k:v for k,v in H.items() if v.bounds[0,0]<-15 and v.bounds[0,1]<5 and v.bounds[1,2]>75})
lever=mgr({'lever':S.H['H50']})
def gap(cm,g,p):return cm.min_distance_single(g,transform=T(-p),return_name=True)
def xhit(cm,g,p):return cm.in_collision_single(g,transform=T(-p),return_names=True)
home=np.array([pinX-380+27.35,pinY+3.0,-204.809])
def motion():
 down=geos(0);up=geos(13)
 print('drop',home,home-S.datum)
 print('park',[(j,*(gap(body,g,S.datum))) for j,g in enumerate(up)])
 print('actuate',[(j,*(gap(body,g,home))) for j,g in enumerate(down)])
 print('lever',[(j,*(gap(lever,g,home))) for j,g in enumerate(down)])
 A,G=S.frame()
 obst=mgr(A);beam=mgr(G)
 q=catd(geos(13,True))
 for j,g in enumerate(up):
  print('static',j,obst.min_distance_single(g,return_name=True))
 print('static min',mgr({k:g for k,g in A.items() if k!=480}).min_distance_single(q,return_name=True))
 print('bridge',gap(beam,q,np.array([0,-122.451,0])))
 # movable contact cylinder and bush carrier throughout lever travel
 for a in np.linspace(0,19,77):
  lever.set_transform('lever',S.rot(a))
  low=0;high=14
  for _ in range(17):
   dy=(low+high)*.5;p=home+[0,dy,0]
   if lever.in_collision_single(down[14],transform=T(-p)):high=dy
   else:low=dy
  if a%1==0:print('arc',a,round(dy,4),gap(body,down[14],p),gap(lever,down[13],p))
if __name__=='__main__':motion()
