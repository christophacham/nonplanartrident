from forks import *
import trimesh
for k in range(3):
 g=formed(k);g=g.translate(tuple(-bounds(g)[0]))
 for b in (True,False):
    name=str(k)+str(b)+'.step'
    cq.exporters.export(g,name,opt={'write_pcurves':b})
    check=cq.importers.importStep(name).val()
    print(k,b,g.isValid(),check.isValid(),len(check.Solids()),g.Volume(),check.Volume(),flush=True)
    if not check.isValid():print('invalid faces',[(i,face.geomType(),bounds(face).ravel().round(2))for i,face in enumerate(check.Faces())if not face.isValid()],flush=True)
 name=str(k)+'.stl'
 g.exportStl(name,.012,.09,relative=False)
 a=trimesh.load_mesh(name)
 print('mesh',k,a.is_volume,a.is_watertight,a.volume,flush=True)
