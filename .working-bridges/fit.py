from pathlib import Path
from zipfile import ZipFile
import json, numpy as np
from collections import defaultdict
D=json.load(open('../outputs/BLDC hex deck/CAD source/lattice.json'))
cells=np.array(D['cells'])*[-1,1]+[-195,195]
ps=np.array(D['portals'])
points=ps[:,:2]*[-1,1]+[-195,195]
pairs=ps[:,3:].astype(int)
g=defaultdict(list)
def add(name,buf):
 m=np.frombuffer(buf,offset=84,dtype=np.dtype([('n','<3f4'),('v','<9f4'),('att','<i2')]))['v'].reshape(-1,3)
 g[name].append([m.min(0),m.max(0)])
z=ZipFile(Path.home()/'Downloads'/'R2 direct 6020 hardware.zip')
for n in z.namelist():
 tag=n[19:-4]
 add(tag,z.read(n))
for n in ['54 RS25 enclosure.stl','55 IEC body.stl']:add(n,Path('../outputs/R2 250',n).read_bytes())
for n in ['52.stl','56.stl']:add(n,Path('../.working-fascia/build',n).read_bytes())
boxes=np.array([x[0] for x in g.values()])

import trimesh as tr
from trimesh.collision import CollisionManager
import io
def loadstl(buf):
 v=np.frombuffer(buf,offset=84,dtype=np.dtype([('n','<3f4'),('v','<9f4'),('att','<i2')]))['v'].reshape(-1,3)
 return tr.Trimesh(v.astype(float),np.arange(len(v)).reshape(-1,3),process=False)
eq=CollisionManager()
obs={}
for n in z.namelist():obs[n[19:-4]]=loadstl(z.read(n))
obs['RS-25 cover']=loadstl(Path('../outputs/R2 250/54 RS25 enclosure.stl').read_bytes())
obs['IEC body']=loadstl(Path('../outputs/R2 250/55 IEC body.stl').read_bytes())
for key,m in obs.items():eq.add_object(key,m)
unit=(cells[pairs[:,0]]-cells[pairs[:,1]])/17.6
across=unit[:,::-1]*[-1,1]

from model import xy
import sys
from shapely import Polygon
def strap():
 def edge(t):
  th=np.linspace(0,np.pi/2,52)
  r=3.55+t
  right=[(1.85+r*np.sin(a),4.80-r*np.cos(a)) for a in th]+[(1.85+r,22.)]
  return [(-u,v) for u,v in right[::-1]]+right
 a=edge(.7);b=edge(-.7);n=len(a);faces=[t for j in range(n-1) for t in [(j,j+1,j+n),(j+1,j+1+n,j+n)]];mesh=tr.creation.extrude_triangulation(np.array(a+b),np.array(faces),3.6)
 mesh.apply_translation([0,0,-1.8]);mesh.apply_transform(tr.transformations.rotation_matrix(-np.pi/2,[1,0,0]))
 return mesh
panel=tr.load(sys.argv[1])
print('panel volume',panel.volume, panel.is_volume)
cm=CollisionManager()
for i in (1,2,3,4):
 p=panel if i==2 else tr.load('../.working-deck-v19/export%d.stl'%i)
 cm.add_object('panel'+str(i),p)
m=strap()
print('tie bounds',m.bounds)
for x,y in xy:
 a=m.copy();a.apply_translation([x,y,-508])
 block=tr.creation.box([6.8,8,5]);block.apply_translation([x,y,-510.5])
 b=tr.creation.box([13,3.6,1.4]);b.apply_translation([x,y,-509.25])
 for ob in [a,b]:
  print(x,y,'to equipment',eq.min_distance_single(ob,return_name=True),'deck gap',cm.min_distance_single(ob,return_name=True),flush=True)
  assert not cm.in_collision_single(ob) and not eq.in_collision_single(ob)
 print('hardware to bridge',eq.min_distance_single(block,return_name=True))
 assert not eq.in_collision_single(block)
for i in [1,2,3,4]:
 n='panel'+str(i)
 assert not cm.in_collision_single(tr.creation.cylinder(radius=2,segment=[[-190.54,154.999,-509.1],[-190.54,154.999,-504.1]]))
print('PASS')
