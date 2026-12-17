from join import *
s=loadb('full')
a=[o.translate((195,0,0)) for o in loadb('../nearr2').Solids()]
feet=[o.translate((195,0,0)) for o in c.importers.importStep('14A Front corners.step').val().Solids()]
for i in [9,6,7]:
 print(i)
 for f in a[i].Faces():
  x,X,y,Y,z,Z=bb(f)
  if f.geomType()!='CYLINDER' or f.Area()<5:continue
  if i==9 and (z>-518 or Z<-593 or (Z<-529 and z>-580)):continue
  k=f._geomAdaptor().Cylinder();u=k.Axis()
  if abs(u.Direction().Z())>.99:print('r%5.2f'%k.Radius(),*np.round(u.Location().Coord(),3),z,Z)
for q in [168,195,167,170]:
 for y in [0,27] if q==195 else [0]:
  for label,v in [('old',a[9]),('new',feet[2])]:
   ds=drill(q,y,-600,-526.15,1.47)
   ks=v.intersect(ds).Solids()
   print('axis',label,q,y,[(bb(j)[4:].tolist(),round(j.Volume(),2)) for j in ks])
for x in [86,147,-86,-147]:
 for r in [1.5,2.9]:
  v=s.intersect(drill(x,0,-590,-525.1,r))
  print('front',x,r,[(bb(j).tolist(),round(j.Volume(),2)) for j in v.Solids()][:3])
