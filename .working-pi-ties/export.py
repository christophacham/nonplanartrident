from design import *
from paths import path
import io,zipfile
down=Path.home()/'Downloads'
def front():
 a=tr.load(down/'R2 51C front with Pi ties.stl');a.apply_translation([195,0,0])
 before=tr.load(ref/'rimlive.stl')
 print('Onshape output',a.is_volume,a.bounds,a.volume,'delta',a.volume-before.volume,flush=True)
 assert a.is_volume and len(a.split())==1 and abs((before.volume-a.volume)-483.922)<.8
 for m in [a,before]:
  k=m.triangles[(np.abs(m.triangles[:,:,1]-10)<.0001).all(1)]
  print('rear rim contact',tr.triangles.area(k).sum(),flush=True)
 a.export('live.stl')
 return a
def models():
 z=zipfile.ZipFile(down/'R2 52 Pi and four USB references.zip')
 obs={}
 for n in z.namelist():
  m=tr.load(io.BytesIO(z.read(n)),file_type='stl');m.apply_translation([195,0,0]);key=n.split(' - ',1)[1].split('.stl')[0];obs[key]=m
 return obs
def build():
 a=front()
 obs=models();print('body count',len(obs))
 print('bounds',tr.util.concatenate(list(obs.values())).bounds)
 for n,t in obs.items():
  if t.bounds[0,0]<-80 or 'USB' in n:print(n,t.bounds.round(2).flatten(),flush=True)
 fixed=tr.collision.CollisionManager();fixed.add_object('front',a)
 print('min',sorted((fixed.min_distance_single(t),k) for k,t in obs.items())[:10])
 print('contacts',[(k,fixed.in_collision_single(t)) for k,t in obs.items() if fixed.in_collision_single(t)])
 for j,d in enumerate([-3.85,-4.2]):
  for theta in [0,12]:
   tie=path(j,d,theta); tcm=tr.collision.CollisionManager();tcm.add_object('tie',tie)
   print('tie',j,theta,'gap to front',tcm.min_distance_single(a),'distances',sorted((tcm.min_distance_single(t),k) for k,t in obs.items())[:6],flush=True)
   if theta:tie.export('demo%d.stl'%j)
if __name__=='__main__':build()
