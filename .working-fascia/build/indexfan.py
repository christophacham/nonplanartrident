from readbay import *
for i in [0,1,5,6]:
 o=c.Shape.importBrep(f'fan{i}.brep')
 print(i,bb(o))
 for j,f in sorted(enumerate(o.Faces()),key=lambda k:-k[1].Area())[:14]:
  print(j,f.geomType(),round(f.Area(),1),bb(f))
