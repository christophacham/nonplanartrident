import numpy as np,zipfile,json,trimesh as tm
from pathlib import Path
import pymeshlab as ml
for n in ['SideR','Bridge1']:
 for f in Path('slice'+n).glob('*.stl'):
  obj=tm.load(f);m=ml.MeshSet();m.add_mesh(ml.Mesh(obj.vertices.copy(),obj.faces.astype(np.int32)));m.compute_selection_by_self_intersections_per_face()
  print(f.name,'volume',obj.is_volume,'pieces',obj.body_count,'intersect',m.current_mesh().face_selection_array().sum())
 with zipfile.ZipFile('release/'+n+'.3mf') as z:
  print(z.testzip(),[i for i in z.namelist() if i.endswith('.gcode')]);d=json.loads(z.read('Metadata/project_settings.config'))
  print({k:d.get(k) for k in ('printer_model','nozzle_diameter','filament_type','wall_loops','sparse_infill_density','enable_support','support_on_build_plate_only','support_threshold_angle','support_style','bridge_speed','layer_height')})
