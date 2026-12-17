from pivot import *
import trimesh
part=disk([0,0],19,0,15).cut(sph([0,0],RADIUS).translate((0,0,15)),*[tube(x,y,-1,16,1.7) for x,y in capXY])
path='Bench fit only/Test socket only.stl'
part.exportStl(path,tolerance=.02,angularTolerance=.08)
m=trimesh.load(path)
m.update_faces(m.nondegenerate_faces()&m.unique_faces());m.remove_unreferenced_vertices();m.export(path)
assert trimesh.load(path).is_volume
