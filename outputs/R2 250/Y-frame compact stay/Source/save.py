from stay import *
import trimesh,sys
from OCP.BRepGProp import BRepGProp
for n,geo in [('Compact stay',compact()),('Rear fork',fork()),('Tie reference',band())]:
 print(n,geo.Volume(),bb(geo),flush=True)
 geo.exportBrep(n+'.brep')
 if n=='Tie reference':continue
 if n=='Rear fork':
  local=moving(geo.translate(tuple(-eyes[2])),basis(2).T,np.zeros(3))
  cq.exporters.export(local,str(out/'Analysis/rearTie.step'))
  geo=local
 g=geo.translate(tuple(-bb(geo)[0]))
 p=out/'Parts'/n;cq.exporters.export(g,str(p)+'.step')
 read=cq.importers.importStep(str(p)+'.step').val()
 print('read',len(read.Solids()),read.isValid(),flush=True)
 g.exportStl(str(p)+'.stl',.01,.08,relative=False)
 obj=trimesh.load_mesh(str(p)+'.stl')
 print('mesh',obj.is_volume,obj.is_watertight,obj.volume,flush=True)
 assert obj.is_volume and obj.is_watertight and read.isValid() and len(read.Solids())==1
