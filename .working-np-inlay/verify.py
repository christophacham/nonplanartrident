import zipfile,json,re,math
from pathlib import Path
import numpy as np, trimesh as tr
import xml.etree.ElementTree as ET
from collections import defaultdict
from shapely import Polygon,Point
from shapely.strtree import STRtree
from shapely.geometry import LineString
from shapely.ops import unary_union
from itertools import combinations
out=Path('../outputs/R2 250/Nonplanar deck')
z=zipfile.ZipFile(next(out.glob('*.3mf')))
assert z.testzip() is None and not any(s.endswith('.gcode') for s in z.namelist())
m=json.loads(z.read('Metadata/project_settings.config'))
print(m['printer_model'],m['filament_colour'],m['filament_type'],m['filament_settings_id'],m['prime_tower_width'],m['enable_prime_tower'])
assert m['filament_type']==['ASA']*3 and m['layer_height']==m['initial_layer_print_height']=='0.2'
meta=ET.fromstring(z.read('Metadata/model_settings.config'))
build=ET.fromstring(z.read('3D/3dmodel.model'))
parts=[];profiles={}
for oid,obj in enumerate(build.findall('.//{*}item')):
 xyz=np.array(obj.get('transform').split(),float).reshape(4,3)[3]
 file=ET.fromstring(z.read('3D/Objects/object_%d.model'%(oid+1)))
 for j,b in enumerate(file.findall('.//{*}object')):
  p=meta.findall('object')[oid].findall('part')[j]
  assert b.get('id')==p.get('id')
  ex=int(p.find('metadata[@key="extruder"]').get('value'))
  assert ex==[1,2+oid][j]
  v=np.array([[u.get(c)for c in 'xyz']for u in b.findall('.//{*}vertex')],float)+xyz
  f=np.array([[u.get(c)for c in ('v1','v2','v3')]for u in b.findall('.//{*}triangle')],int)
  t=tr.Trimesh(v,f)
  assert t.is_volume and t.nondegenerate_faces().all() and t.unique_faces().all()
  assert t.bounds[0,2]>-1e-4 and t.bounds[0,2]<.0001
  assert (t.bounds[0,:2]>5).all()and(t.bounds[1,:2]<[335,315]).all()
  print(oid,j,ex,t.bounds.round(3).tolist(),round(t.volume,3))
  if j:
   assert abs(t.bounds[1,2]-.6)<1e-6
   pgs=[]
   for s in t.split():
    mask=s.triangles[:,:,2].max(1)<.001
    pgs.append(unary_union([Polygon(v[:,:2]) for v in s.triangles[mask]]))
   profiles[ex-1]=pgs
  parts.append(t)
assert len(profiles[1])==4 and len(profiles[2])==20
g=Path('printQA/plate_1.gcode')
layer=0;tool=-1;xy=[0,0];paths=defaultdict(list)
for l in g.open():
 if l.startswith('; CHANGE_LAYER'):layer+=1
 if layer>4:break
 if l.startswith('; FEATURE:'):feat=l[11:].strip()
 if re.fullmatch(r'T[012]\s*',l):tool=int(l[1])
 if l.startswith(('G0 ','G1 ','G2 ','G3 ')):
  arg={k:float(v)for k,v in re.findall(r'([XYE])(-?(?:\d+\.?\d*|\.\d+))',l)}
  new=[arg.get('X',xy[0]),arg.get('Y',xy[1])]
  if layer and arg.get('E',0)>0 and new!=xy and feat in ('Outer wall','Inner wall','Bottom surface','Internal solid infill','Gap infill'):paths[layer,tool].append(LineString([xy,new]))
  xy=new
for k in [1,2,3]:
 for tool in [1,2]:
  pp=profiles[tool];tree=STRtree(paths[k,tool]);counts=[len(tree.query(p,predicate='intersects')) for p in pp];print('layer',k,'tool',tool,'profile hits',sum(c>0 for c in counts),'of',len(pp),'minimum moves',min(counts));assert min(counts)
assert not paths[4,1] and not paths[4,2]
print('Passed')
