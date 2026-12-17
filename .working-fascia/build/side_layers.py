import trimesh as tr,numpy as np,sys
from manifold3d import Mesh,Manifold
from shapely.geometry import Polygon
m=tr.load(sys.argv[1]+'.stl'); v=m.vertices
if v[:,0].mean()<-100:v=np.stack([v[:,1],-v[:,2]-520,v[:,0].max()-v[:,0]],1)
else:v=np.stack([v[:,1],v[:,2]+520,v[:,0]-v[:,0].min()],1)
b=Manifold(Mesh(np.array(v,dtype=np.float32),np.array(m.faces,dtype=np.uint32)))
print('shape',m.is_volume,b.volume(),b.status(),v.max(axis=0),flush=True)
if b.volume()<1:quit()
for j in range(round(np.ptp(v[:,2])/.2)):
 p=b.slice(.1+j*.2).simplify(.003)
 if not j:print('base',p.area(),len(p.decompose()),flush=True)
 else:
  islands=[(round(s.area(),2),np.round(s.bounds(),1)) for s in p.decompose() if s.area()>.015 and (s^last).area()<1e-5]
  k=p-last.offset(.32,quality=10)
  if k.area()>3 or islands:
   print(j+1,round(.1+j*.2,2),round(k.area(),1),len(islands),'floating',islands[:2],flush=True)
   if k.area()>50:
    print('zones',[(round(s.area(),2),np.round(s.bounds(),1)) for s in sorted(k.decompose(),key=lambda a:-a.area())[:5]])
 last=p
