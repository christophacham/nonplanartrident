from study import *
import trimesh as tr
from trimesh.collision import CollisionManager
tip=np.array([-195.004,153.251,-205.4488])
v,f=D['head'];v=v[:,:3]-tip;f=f[(v[f,2].min(1)<55)]
mesh=tr.Trimesh(v,f,process=False);mesh.remove_unreferenced_vertices()
cm=CollisionManager();cm.add_object('head',mesh);sc=tri(v,f)
def pose(az,el,r=34.5):
 a,e=np.deg2rad([az,el])
 d=np.array([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)])
 right=np.array([np.cos(a),np.sin(a),0]);up=np.cross(d,right)
 T=np.eye(4);T[:3,:3]=np.array([right,up,-d]).T;T[:3,3]=d*r
 return T
def test(az,el,r):
 T=pose(az,el,r);p=T[:3,3]
 obj=tr.creation.box(extents=[20,9.5,7.3]).apply_translation([0,0,3.55]).apply_transform(T)
 gap=cm.min_distance_single(obj)
 hits=cast(sc,np.array([p]),np.array([-p]))
 return gap,round(obj.bounds[0][2],1),round((1-hits['tfar'][0])*r,2)
if __name__=='__main__':
 for r in [34.5,40,45,50,55]:
  for e in [12,16,20,25,30,35,40]:
   ok=[]
   for a in range(0,181,5):
    g,h,b=test(a,e,r)
    if g>1 and h>2 and b<1:ok.append((a,round(g,1),h))
   print(r,e,len(ok),ok[:3],ok[-2:])
 print('front')
 for e in (10,15,20,25,30,35,40):print(e,[test(a,e,34.5)for a in (0,30,60,90)])
