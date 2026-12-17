from design import *
cms=[]
for i in range(4):
 w=tr.load(ref/f'../w{i}.stl')
 cm=tr.collision.CollisionManager();cm.add_object(str(i),w);cms.append(cm)
def distances(y):
 # signed side limits of each cable by height over the full width of the strap
 import shapely as sh
 out=[]
 for i in range(4):
  w=tr.load(ref/f'../w{i}.stl')
  p=w.slice_plane([0,y-1.8,0],[0,1,0]).slice_plane([0,y+1.8,0],[0,-1,0])
  out.append(sh.convex_hull(sh.MultiPoint(p.vertices[:,[0,2]]-[0,z])))
 return out
for j,(l,r,y) in enumerate(sites):
 mats=distances(y)
 for name,xx,ids in [('left',l,[3] if j==0 else [1,2]),('right',r,[1,2] if j==0 else [0])]:
  import shapely as sh
  a=np.arange(xx-1.0,xx+1.01,.05);delta=np.arange(-4.5,5.01,.05)
  p0,p1=np.meshgrid(a,delta)
  lin=sh.linestrings(np.stack([np.stack([p0.ravel(),np.zeros(p0.size)],axis=1),np.stack([(p0+p1).ravel(),np.full(p0.size,14)],axis=1)],axis=1))
  ds=np.array([sh.distance(lin,mats[i]) for i in ids]).min(axis=0)-.7
  for rad in [.25,.6,1]:
   sc=ds-.028*np.abs(p1.ravel())-.07*np.abs(p0.ravel()-xx)
   sc[np.abs(p0.ravel()-xx)>rad+.01]=-99
   t=np.argmax(sc);print(j,name,rad,np.round([p0.ravel()[t],p1.ravel()[t],ds[t]],3))
