from collar import *
v=cover()
v.exportBrep('src16.brep')
for j,f in enumerate(v.Faces()):
 b=box(f)
 if b[4]>23.4 or b[1]<-.1:continue
 print(j,f.geomType()[:4], round(f.Area(),2),b.round(3),'r %.3f'%BRepAdaptor_Surface(f.wrapped).Cylinder().Radius() if f.geomType()=='CYLINDER' else '')
for i in [1,3,54,26]:
 g=current(i);print(i,box(g).round(3))
