from flushside import *
from spares import gasket
from sidehardware import sethw
for i,tag in [(3,'realSR'),(2,'realSL')]:
 o,x,s,y,z,shift=calc(i)
 hw=dict(sethw(i,shift))
 fs=c.Shape.importBrep(tag+'.brep')
 ids=[0,3] if i==3 else [9,5]
 for j in range(2):
  a=y+25+75*j
  cpos=x+s*(1 if i==3 else 10)
  foil= c.Solid.makeCylinder(27.5,10,(cpos,a,z-25),(s,0,0))
  if i==3:
   g=gasket(j)
   print('spacer clearance to blade sweep',g.distance(foil),flush=True)
   for k,t in hw.items():
    if abs(t.Center().y-a)>34:continue
    if k in [0,3]:continue
    v=g.intersect(t)
    if v.Solids():print('spacer intersection',k,v.Volume())
  print('side to swept cylinder',i,j,fs.distance(foil),flush=True)
 for k,t in hw.items():
  if k in ids:continue
  v=fs.intersect(t)
  print(i,k,'collision',round(v.Volume(),6) if v.Solids() else 0,flush=True)
