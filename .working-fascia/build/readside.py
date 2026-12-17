from openrear import *
for i in [2,3]:
 s=loadb('../flush/'+str(i))
 print('side',i,bb(s),s.Volume())
 for j,f in sorted(enumerate(s.Faces()),key=lambda k:-k[1].Area())[:13]:
  print(j,f.geomType(),round(f.Area(),1),bb(f),np.round(f.normalAt().toTuple(),2))
 for j,f in enumerate(s.Faces()):
  if f.geomType()=='CYLINDER' and abs(f._geomAdaptor().Axis().Direction().X())>.999 and f.Area()>18:
   print(j,'r',round(f._geomAdaptor().Radius(),2),round(f.Area(),1),bb(f))
