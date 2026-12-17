from clean import *
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
def vol(g):
 t=GProp_GProps()
 BRepGProp.VolumeProperties_s(g.wrapped,t,1e-7)
 return t.Mass()
a=read('sunk4');b=q.Shape.importBrep('new.brep')
print('BRep compared',vol(a),vol(b),vol(a)-vol(b),flush=True)
for i in (248,250,258):
 g=read('rearhw'+str(i))
 print(i,bounds(g),'volume overlap before and after',[(k.distance(g),[v.Volume() for v in k.intersect(g).Solids()]) for k in (a,b)],flush=True)
