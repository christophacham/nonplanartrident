import trimesh as tr,math
from pathlib import Path
for i,v in enumerate([.5,2.5]):
 m=tr.load('Direct/Right skirt.stl')
 m.apply_transform(tr.transformations.euler_matrix(0,0,math.radians(v)))
 m.apply_translation([-m.bounds[:,0].mean(),-m.bounds[:,1].mean(),-m.bounds[0,2]])
 m.export(f'compareDirect/change{i}.stl')
 print(m.extents,m.is_volume)
 text=Path('done3mf.py').read_text().replace('DDplate','directvar'+str(i)).replace(" m=tr.load('Direct/'+name+'.stl')"," m=tr.load('compareDirect/change"+str(i)+".stl' if 'skirt' in name else 'Direct/'+name+'.stl')")
 Path(f'compareDirect/var{i}.py').write_text(text)
