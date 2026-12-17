from tube import *
from mark import piece
import manifold3d as mf
from scipy.spatial import cKDTree
def solid(o):
 a=mf.Manifold(mf.Mesh(np.asarray(o.vertices,dtype=np.float32),np.asarray(o.faces,dtype=np.uint32)))
 assert a.status()==mf.Error.NoError, a.status()
 return a
examples['E']=(2.5,examples['E'][1][:-2]+[[-69,366,-513,7],[-56,366,-513,0]])
sites={'L':(2,-373.2,256,3),'R':(1,-28.5,105,3),'E':(1,-69,366,4),'U':(1,-146,366,4)}
if __name__=='__main__':
 for k in list(nodes):
  if k.startswith(('01 ','02 ','03 ','04 ')):del nodes[k];del boxes[k]
 def add(k,m):
  nodes[k]=np.asarray(m.vertices),np.asarray(m.faces)
  boxes[k]=m.bounds
 for i in (1,2):
  o=piece(i)
  d=solid(o)
  for k,(num,x,y,r) in sites.items():
   if num!=i:continue
   cyl=mf.Manifold.cylinder(14,r,quality=96).translate([x,y,-511])
   print(k,'depth',(d^cyl).volume()/(np.pi*r*r))
   d=d-cyl
  assert d.status()==mf.Error.NoError
  mesh=d.to_mesh()
  add('sample '+str(i),tr.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts,process=False))
 for k,(v,f) in pickle.load(open('../.working-full/newobs.pkl','rb')).items():add(k,tr.Trimesh(v,f,process=False))
 for k,(r,pp) in examples.items():
  print(k, tubecheck(pp,r,ignore=['41 12','cpap1','fan1','fan7'],reach=1.6))
  path=rounded(pp,.1)
  print(k,'crossing',path[np.argmin(abs(path[:,2]+500))], 'to surface length', np.linalg.norm(np.diff(path[path[:,2]>=-500],axis=0),axis=1).sum().round(2))
  for kk in ['fan0','fan6','923 ','921 ']:
   if not any(t.startswith(kk)for t in nodes):continue
   for n in nodes:
    if n.startswith(kk):
     t=tr.Trimesh(*nodes[n],process=False);q=(path[:,2]<-419) & (path[:,2]>-500)
     if not q.any():continue
     if not ((t.bounds[0]<path[q].max(0)+1)&(t.bounds[1]>path[q].min(0)-1)).all():continue
 print('models',len(nodes))
