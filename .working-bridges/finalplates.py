from pathlib import Path
import sys,trimesh as tr,numpy as np
from prepare import names
side=sys.argv[1]
projects={'E':[(6,-90,170,160)],'D':[(1,-90,170,160)],'C':[(1,-90,170.9,110),(2,0,170,260)],'A':[(0,90,170,110),(2,0,170,262)],'B':[(1,-90,170.9,117),(3,180,170,266)],'Test':[(4,0,143,160),(5,0,197,160)]}
name={'E':'R2 - cable tie test','D':'R2 - 02 Power with integrated cable ties','C':'R2 - Replacement panels 02 and 03','A':'R2 - Controller and front','B':'R2 - Power and rear','Test':'R2 - Heat-set joint test'}[side]
folder=Path('final'+side);folder.mkdir(exist_ok=True)
from shapely.geometry import MultiPoint
t=[];hulls=[]
for j,angle,x,y in projects[side]:
 part=names[j]
 m=tr.load('kit/'+part+'.stl')
 m.apply_transform(tr.transformations.euler_matrix(0,0,np.deg2rad(angle)))
 m.apply_translation([-m.bounds[:,0].mean(),-m.bounds[:,1].mean(),-m.bounds[0,2]])
 m.vertices=m.vertices.astype('float32');m.merge_vertices();m.update_faces(m.unique_faces() & m.nondegenerate_faces());m.remove_unreferenced_vertices()
 if not m.is_volume:m.fill_holes()
 assert m.is_volume
 m.export(str(folder/f'body{j}.stl'))
 hull=MultiPoint(m.vertices[:,:2]+np.array([x,y])).convex_hull
 print(side,j,hull.bounds,flush=True)
 for other in hulls:print('separation',hull.distance(other))
 hulls.append(hull)
 t.append((m,part,x,y))
src=Path('../.working-fascia/build/flushprint.py').read_text()
from types import SimpleNamespace
code='import zipfile, json\n'+src[src.index('with zipfile.ZipFile('):]
code=code.replace("rimpack/H2S - curved front.3mf","../outputs/BLDC hex deck/BLDC hex deck - H2S - 4mm.3mf")
exec(code)
