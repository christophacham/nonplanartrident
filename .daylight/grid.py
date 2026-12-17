exec(open('scan.py').read().split('for name,')[0])
v,f=obs['01 Controller and BLDC']
from trimesh.ray.ray_pyembree import RayMeshIntersector
m=RayMeshIntersector(tr.Trimesh(v,f,process=False))
x,y=np.mgrid[-32:-10:.25,365:380:.25];p=np.c_[x.flatten(),y.flatten(),np.full(x.size,-492)]
valid=~m.intersects_any(p,np.tile([0,0,-1.],(len(p),1)))
from scipy.ndimage import distance_transform_edt
z=distance_transform_edt(valid.reshape(x.shape))*.25
a=np.vstack([pts(q)for q in segs.values()if len(q)>1]);a=a[(a[:,2]<-483)&(a[:,2]>-522)]
wd=cKDTree(a[:,:2]).query(p[:,:2])[0].reshape(x.shape)
for j in np.arange(366,380):
 mask=(z>1)&(wd>1.8)&(y==j);print(j,x[mask])
