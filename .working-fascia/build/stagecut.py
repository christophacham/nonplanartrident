from readbay import *
from flank import calc
for i in [2,3]:
 o,x,s,y,z,shift=calc(i)
 print(i,'orig',o.isValid())
 plane=c.Solid.makeBox(3,170,82,(x if s>0 else x-3,111,-591))
 for k in [o.cut(plane),o.cut(plane).clean()]:
  print('trim',k.isValid(),k.Volume(),flush=True)
 k=o.cut(plane)
 k.exportBrep('cutside%d.brep'%i)
