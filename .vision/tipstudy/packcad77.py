from p77 import *
from fix76 import curved
from emit76 import parts76
from pathlib import Path
import shutil
dem=dst/'CAD';dem.mkdir(exist_ok=True)
def modulepieces():
 l=P-.51*U
 for name,g,c in parts76():
  if name=='Flex core 4':
   g=curved([l+D*9.12,l+D*11.49,[0,-25.66,17.78],[0,-25.66,17.79],[.74,-25.4,19.60],[1.73,-24.91,19.95],[3.11,-24.7,19.98],[5.02,-24.7,19.98]],.131,.86) if False else curved([l+D*9.12,l+D*11.49,[0,-25.66,17.78],[.74,-25.4,19.60],[1.73,-24.91,19.95],[3.11,-24.7,19.98],[5.02,-24.7,19.98]],.131,.86)
  yield name,g,c
def add(a,name,g,c):
 assert g.isValid() and len(g.Solids())==1,name
 a.add(g.Solids()[0].translate(tuple(datum)),name=name,color=cq.Color(*[i/255 for i in bytes.fromhex(c)]))
mod=list(modulepieces())
for k,nm in zip('ABC',['A Pinch collar','B Locking fork','C Padded bridge']):
 a=cq.Assembly(name=nm)
 n=0
 for name,mesh,c,off in pickle.load(open('v77/'+k+'.pkl','rb')):
  if name=='Socket':continue
  g=cq.Shape.importBrep('v77/'+k+name+'.brep')
  add(a,name,g,c);n+=1
  if name=='Plate':
   print(k,mesh.is_volume,mesh.body_count,flush=True)
   assert mesh.is_volume and mesh.body_count==1
   g.translate(tuple(datum)).exportStep(str(dem/(nm+' - cover only.step')))
 for name,g,c in mod:add(a,name,g,c);n+=1
 path=dem/(nm+'.step')
 a.export(str(path))
 bk=cq.importers.importStep(str(path)).solids().vals()
 print('step',k,len(bk),all(x.isValid()for x in bk),flush=True)
 assert n==len(bk)and all(x.isValid()for x in bk)
