from readbay import *
a=get(53).Solids()
for idx in [0,1,2,3,5,6,8,9]:
 o=a[idx];print(idx,bb(o),flush=True)
 for j,f in enumerate(o.Faces()):
  if f.geomType()=='CYLINDER' and abs(f._geomAdaptor().Axis().Direction().X())>.999 and 1.1<f._geomAdaptor().Radius()<2.75 and f.Area()>12:
   print(j,round(f._geomAdaptor().Radius(),3),bb(f))
 o.exportBrep('fan'+str(idx)+'.brep')
