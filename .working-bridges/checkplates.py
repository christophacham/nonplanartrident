from pathlib import Path
import numpy as np,trimesh as tr,zipfile,xml.etree.ElementTree as E,json,re
from shapely.geometry import MultiPoint
for side in ['D','B','C']:
 parent=Path('final'+side)
 file=Path((parent/'filename.txt').read_text())
 z=zipfile.ZipFile(file)
 assert z.testzip() is None and not any(k.endswith('.gcode') for k in z.namelist())
 cfg=json.loads(z.read('Metadata/project_settings.config'))
 assert cfg['enable_support']=='1' and cfg['support_on_build_plate_only']=='1'
 assert 'nut' not in z.read('Metadata/model_settings.config').decode().lower()
 root=E.fromstring(z.read('3D/3dmodel.model'));items=root.findall('.//{*}item')
 print(side,file.name,'bodies',len(items),'brim',cfg['brim_width'])
 assert len(items)==(1 if side=='D' else 2)
 hull=[]
 for j,item in enumerate(items,1):
  base=np.array(item.get('transform').split(),dtype=float).reshape(4,3)[-1]
  p=E.fromstring(z.read('3D/Objects/object_'+str(j)+'.model'))
  def get(k,keys,t):return np.array([[e.get(v) for v in keys] for e in p.findall('.//{*}'+k)],dtype=t)
  m=tr.Trimesh(get('vertex','xyz',float)+base,get('triangle',['v1','v2','v3'],int))
  print(j,m.is_volume,len(m.faces),sum(~m.nondegenerate_faces()),sum(~m.unique_faces()),m.bounds.round(3).flatten(),round(m.volume,2))
  assert m.is_volume and m.nondegenerate_faces().all() and m.unique_faces().all()
  assert abs(m.bounds[0][2])<.0001 and m.bounds[0][0]>5 and m.bounds[0][1]>5 and m.bounds[1][0]<335 and m.bounds[1][1]<315
  h=MultiPoint(m.vertices[:,:2]).convex_hull
  for other in hull:print('separation',other.distance(h));assert other.distance(h)>9
  hull.append(h)
 r=json.loads((parent/'result.json').read_text())
 assert r['return_code']==0 and r['sliced_plates'][0]['warning_message']==''
 first=False;pts=[];ft=''
 with (parent/'plate_1.gcode').open() as f:
  for l in f:
   if l.startswith('; CHANGE_LAYER'):
    if first:break
    first=True
   if l.startswith('; FEATURE: '):ft=l[11:].strip()
   if first and l.startswith(('G1 ','G2 ','G3 ')) and ' E' in l and ft not in ('Custom','Prime tower'):
    m=re.match('G[123] X([-.0-9]+) Y([-.0-9]+)',l)
    if m:pts.append([float(m[1]),float(m[2])])
 pts=np.array(pts);print('first incl brim',pts.min(axis=0),pts.max(axis=0));assert np.all(pts.min(axis=0)>0) and np.all(pts.max(axis=0)<[340,320])
 print('duration',r['sliced_plates'][0]['total_predication']/3600,'mass',r['sliced_plates'][0]['filaments'][0]['total_used_g'])
