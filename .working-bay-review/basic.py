import numpy as np,trimesh as tr, pickle, json
from pathlib import Path
import zipfile,io
src=pickle.load(open('../.working-loom/obs.pkl','rb'))
def mkey(k):
 return k.split()[0] if k.split()[0].isdigit() and len(k.split()[0])==4 else k
data={mkey(k):v for k,v in src.items()}
cache={}
def obj(k):
 if k not in cache:cache[k]=tr.Trimesh(*data[k])
 return cache[k]
conns=['2780','2782','2783']
corner=conns+['2784','2779','2781']
def overlap(a,b):
 return ((a.bounds[1]>b.bounds[0])&(a.bounds[0]<b.bounds[1])).all()
def vol(a,b):
 if not overlap(a,b):return 0.
 try:return a.intersection(b,engine='manifold',check_volume=False).volume
 except Exception as e:print('error',str(e)[:50]);return -1
if __name__=='__main__':
 for n in ['04 Rear corner','02 Power','2784','2780','2782','2783','2779','2781','7407','Rear IEC - matched half hex','1040','01 Controller and BLDC','56 6']:
  if n not in data:continue
  a=obj(n);print(n,a.bounds.round(2).flatten(),a.is_volume,round(a.volume,1),flush=True)
 for k in corner:
  a=obj(k)
  coll=tr.collision.CollisionManager();coll.add_object(k,a)
  for n,(v,f)in data.items():
   if n in corner:continue
   if (v.min(0)>=a.bounds[1]+.3).any() or (v.max(0)<=a.bounds[0]-.3).any():continue
   b=obj(n);gap=coll.min_distance_single(b)
   if gap<.3:print(k,n,'gap',round(gap,4),'solidVol',round(vol(a,b),2),flush=True)
 for k in ['2784','2780','2782','2783']:
  a=obj(k);b=obj("04 Rear corner")
  hit=a.intersection(b,engine='manifold',check_volume=False)
  if len(hit.faces):print('interference',k,round(hit.volume,2),hit.bounds.flatten().round(3));hit.export(k+'.stl')
