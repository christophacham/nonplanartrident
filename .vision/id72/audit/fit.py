from zone import *
import cadquery as cq
import sys,json,base64
from pathlib import Path
from functools import lru_cache
dst=Path('../../../outputs/R2 250/Thermal and Z study');dst.mkdir(exist_ok=True)
g=cq.Assembly(name="Three scale positions - study only")
parts=[];data=[]
def block(p,s):return cq.Workplane('XY').box(*s).translate(tuple(p)).val()
def bar(name,shape,col,tag,i):
 assert shape.isValid()and len(shape.Solids())==1
 g.add(shape.Solids()[0],name=name,color=cq.Color(*[x/255 for x in bytes.fromhex(col)]))
 v,f=shape.tessellate(.04,.17);v=np.array([q.toTuple()for q in v]);f=np.array(f)
 parts.append((name,shape))
 def encode(x):return base64.b64encode(np.ascontiguousarray(x).tobytes()).decode()
 m=tm.Trimesh(v,f)
 if tag.startswith('read'):
  r=tm.convex.convex_hull(np.vstack([v-[0,0,110],v+[0,0,90]]))
  v=v-base
 else:r=m
 print(name, 'fixed',J.min_distance_single(r,return_name=True),'fork',U.min_distance_single(m,return_name=True),flush=True)
 data.append([tag,col,encode(v.astype('f4')),encode(f.astype('u4'))])
bedSTEP=cq.importers.importStep("../../../outputs/R2 250/Y-frame 120 degree concept/5M Y120 - adjustable bed.step").solids().vals()
for n,c,v,f in json.load(open('../sense/addons.json')):
 if n in ['ref','air']:
  mm=tm.Trimesh(np.frombuffer(base64.b64decode(v),'f4').reshape(-1,3),np.frombuffer(base64.b64decode(f),'u4').reshape(-1,3),process=False); J.add_object(n+str(mm.centroid),mm)
for j,(station,x,y,side) in enumerate([('Left',-400.,0.,-1),('Right',9.9997,0.,1),('Rear',-185.,390.,1)]):
 def at(dx,z=-350.):return [x+side*dx,y,z]
 bar(station+' backing',block(at(1),[2,14,280]),'667787','tape',j)
 bar(station+' magnetic strip',block(at(3),[2,10,280]),'ebb441','tape',j)
 bar(station+' readhead envelope',block(at(9,-349),[8,16,30]),'ff7c22','read'+str(j),j)
 if j!=2:
  pts=[(5,8),(13,8),(13,34),(-.1,34),(-.1,22),(5,22)]
  pts=[(x+side*u if u>0 else (-399.9 if j==0 else 9.9),y+v)for u,v in pts]
 else:
  pts=[(-180,382),(-172,382),(-172,367),(-166,367),(-166,359),(-176.2,359),(-177,367),(-176,367),(-176,375),(-180,375)]
 q=cq.Workplane('XY',origin=(0,0,-352)).polyline(pts).close().extrude(6).val()
 if j==2:q=q.cut(bedSTEP[176]).clean()
 bar(station+' bracket allowance',q,'04acb2','read'+str(j),j)
for i,(n,s)in enumerate(parts):
 for n2,s2 in parts[:i]:
  if s.BoundingBox().isInside(s2.BoundingBox())or s.intersect(s2).Volume()>.0001:print('Check',n,n2)
g.export(str(dst/'Scale locations - level.step'))
result=cq.importers.importStep(str(dst/'Scale locations - level.step')).solids().vals()
assert len(result)==12 and all(o.isValid()for o in result)
json.dump(data,open('newscales.json','w'))
