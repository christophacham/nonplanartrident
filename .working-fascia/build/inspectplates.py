import numpy as np,trimesh as tr,zipfile,xml.etree.ElementTree as E,json
from pathlib import Path
from shapely.geometry import MultiPoint
for side in ['Left','Right']:
 z=zipfile.ZipFile('flankpack/H2S - '+side+' skirt.3mf')
 assert z.testzip() is None and not any(k.endswith('.gcode') for k in z.namelist())
 cfg=json.loads(z.read('Metadata/project_settings.config'))
 print(side,[(k,cfg[k]) for k in ['printer_settings_id','enable_support','wall_loops','brim_width','top_shell_layers','bottom_shell_layers','sparse_infill_pattern','sparse_infill_density','layer_height']])
 root=E.fromstring(z.read('3D/3dmodel.model'))
 items=root.findall('.//{*}item')
 assert len(items)==(1 if side=='Left' else 3)
 hull=[]
 for j,item in enumerate(items,1):
  base=np.array(item.get('transform').split(),dtype=float).reshape(4,3)[-1]
  p=E.fromstring(z.read('3D/Objects/object_'+str(j)+'.model'))
  def get(k,keys,t):return np.array([[e.get(v) for v in keys] for e in p.findall('.//{*}'+k)],dtype=t)
  m=tr.Trimesh(get('vertex','xyz',float)+base,get('triangle',['v1','v2','v3'],int))
  print(j,m.is_volume,len(m.faces),sum(~m.nondegenerate_faces()),sum(~m.unique_faces()),m.bounds,m.volume)
  assert m.is_volume and m.nondegenerate_faces().all() and m.unique_faces().all()
  assert abs(m.bounds[0][2])<.0001 and m.bounds[0][0]>5 and m.bounds[0][1]>5 and m.bounds[1][0]<335 and m.bounds[1][1]<315
  h=MultiPoint(m.vertices[:,:2]).convex_hull
  for other in hull:print('distance',other.distance(h));assert other.distance(h)>9
  hull.append(h)
 r=json.loads(Path('flushplate'+side+'/result.json').read_text())
 assert r['return_code']==0 and r['sliced_plates'][0]['warning_message']=='' and r['sliced_plates'][0]['times']['support_toolpath_time']==0
