from v14 import *
import sys
sys.path.insert(0,str(folder.parent/'.working-dock'))
import screen as S
import trimesh.transformations as tf
from trimesh.transformations import translation_matrix as T
delta=np.array([60.5,30.95,0])
head={k:m.copy().apply_translation(delta) for k,m in S.H.items() if m.bounds[1,2]>67 and m.bounds[0,0]<-15 and m.bounds[0,1]<16}
client=S.cm(head)
arm=S.cm({'lever':head['H50']})
fixedhead=S.cm({k:m for k,m in head.items() if k!='H50'})
def rotate(x,z,ang):return tf.rotation_matrix(radians(ang),[0,-1,0],[x,0,z])
def sweepAngle(x,z,lift=13):
 u=pinX-x
 return degrees(asin((82.6+lift-z)/np.hypot(u,82.6-z))-np.arctan2(82.6-z,u))
if __name__=='__main__':
 t=mesh(fil(cyl((33.15,27.95,82.6),Z,1.5,17),.32,'<Z'))
 for x in (10,14.4,15.55,16.5):
  for z in (80,82,84,86,87.5,88.5,89.5,90.5,93):
   end=sweepAngle(x,z)
   a=[]
   for ang in np.linspace(0,end,40):
    tr=rotate(x,z,ang)
    d,k=client.min_distance_single(t,transform=tr,return_name=True)
    a.append((round(d,3),k,round(float(ang),1)))
   print(x,z,round(end,2),min(a),a[-1])
