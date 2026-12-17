from bounds import *
import csv,trimesh as tr
from trimesh.collision import CollisionManager
v,f=load('.feed43/motion/corner/render')['fixed'];v=v[:,:3]
for row in csv.DictReader(open('../outputs/R2 250/70 CEF/Stations.csv')):
 p=np.array([float(row['Lens '+c]) for c in 'XYZ']);d=np.array([float(row['Axis '+c]) for c in 'XYZ'])
 d/=np.linalg.norm(d)
 ex=np.cross(d,[0,0,1]);ex/=np.linalg.norm(ex);ey=np.cross(ex,d)
 R=np.stack([ex,ey,-d],1)
 cm=CollisionManager()
 ix=f[(np.linalg.norm(v-p,axis=1)<115)[f].any(axis=1)]
 mm=tr.Trimesh(v,ix,process=False);mm.remove_unreferenced_vertices()
 cm.add_object('frame',mm)
 print(row['ID'],p)
 for w,depth in [(15,22),(15,30),(32,28),(45,53)]:
  for off in [0,4,6,8,10,12,14,16,18,20]:
   h=tr.creation.box([w,w,depth]);h.vertices=h.vertices@R.T+p+d*(off-depth/2)
   pts=h.vertices
   space=min(pts[:,1].min()+10,400-pts[:,1].max(),pts[:,0].min()+400,10-pts[:,0].max())
   dist=cm.min_distance_single(h)
   if off==0 or space>1 and dist>1:print(w,depth,off,'frame',round(dist,2),'outer margin',round(space,2))
   if space>1 and dist>1:break
