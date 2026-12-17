import trimesh as tr
from hardware import *
import io,zipfile
from trimesh.collision import CollisionManager
def obj(o):
 v,f=o.tessellate(.023,.15);m=tr.Trimesh([q.toTuple() for q in v],f)
 return m
def load(zipname,match):
 z=zipfile.ZipFile(Path.home()/'Downloads'/zipname)
 return [tr.load(io.BytesIO(z.read(i)),file_type='stl') for i in z.namelist() if match in i]
usb=load('R2 52 Pi and four USB references.zip','USB ')
front=tr.load(Path.home()/'Downloads/R2 51C front with Pi ties.stl')
power=load('R2 50B four-panel comparison.zip','02 Power')[0]
revised()
for (name,s,c,g),_ in hw():
 k=name.split()[0]
 if not k.startswith(('TD','TU','TLF1','TLF2')):continue
 t=obj(s);cm=CollisionManager();cm.add_object('part',t)
 for p,m in enumerate([front,*usb] if k.startswith('TU') else [power]):
  print(k,p,round(cm.min_distance_single(m),3),cm.in_collision_single(m),flush=True)
