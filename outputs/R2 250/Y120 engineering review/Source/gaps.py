from trilift import *
from pathlib import Path
import trimesh as t,json,base64
ar=Path(os.environ['AR'])/'Analysis'
z=t.collision.CollisionManager()
for name,vs,fs,c,m,k in json.load(open('sim120/static.json')):
 if k==923:
    q=t.Trimesh(np.frombuffer(base64.b64decode(vs),'f').reshape(-1,3),np.frombuffer(base64.b64decode(fs),'uint32').reshape(-1,3),process=False)
    z.add_object('cover',q)
for n in ['rearTie','rearOffset','rearShort']:
 f=cq.importers.importStep(str(ar/(n+'.step'))).val()
 g=turn(f,-90).translate(tuple(eyes[2]-origin120+[0,0,-110]))
 vs,fs=g.tessellate(.02,.10)
 m=t.Trimesh(np.array([v.toTuple()for v in vs]),fs,process=False)
 print(n,m.is_volume,z.min_distance_single(m),z.in_collision_single(m))
