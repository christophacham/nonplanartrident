import numpy as np,math,re
from shapely.geometry import LineString,Polygon,MultiLineString
from shapely import linestrings,intersection,length
from shapely.ops import unary_union
import manifold3d as md, trimesh as tr
m=tr.load('rearpack/Front - one color.stl')
m.apply_translation([170,160,0])
M=md.Manifold(md.Mesh(np.array(m.vertices,dtype=np.float32),np.array(m.faces,dtype=np.uint32)))
print(M.status())
assert M.volume()>210000
xy=None;z=0;feature='';first=[];jobs={}
coords=re.compile('([XYE])(-?[.0-9]+)')
n=0
with open('rearcheck/plate_1.gcode') as f:
 for line in f:
  if line.startswith('; Z_HEIGHT: '):z=float(line[12:]);n+=1
  if line.startswith('; FEATURE: '):feature=line[11:].strip()
  if line.startswith(('G1 ','G0 ','G2 ','G3 ')) and ('X' in line or 'Y' in line):
   d={k:float(v) for k,v in coords.findall(line)}
   p=(d.get('X',xy[0] if xy else 0),d.get('Y',xy[1] if xy else 0))
   if xy and d.get('E',0)>0 and z>0 and feature not in ('Custom','Prime tower','Flush'):
    if z==.2:first.append(p)
    if feature in ('Bridge','Overhang wall'):jobs.setdefault((z,feature),[]).append((xy,p))
   xy=p
print('layers',n,'footprint w brim',np.min(first,axis=0),np.max(first,axis=0),'checks',len(jobs))
results={}
for (z,f),ls in jobs.items():
 prev=M.slice(z-.30).simplify(.002)
 poly=Polygon()
 for t in prev.to_polygons():
  if len(t)>2:poly=poly.symmetric_difference(Polygon(t).buffer(0))
 l=linestrings(ls)
 from shapely import difference
 raw=difference(l,poly)
 a=length(raw)
 k=np.argmax(a)
 if a[k]>.1:results.setdefault(f,[]).append((round(float(a[k]),2),z,np.round(ls[k],2)))
for k,v in results.items():
 print(k,'worst',len(v))
 for item in sorted(v,reverse=True,key=lambda a:a[0])[:5]:print(*item)
