from join import *
a=[o.translate((195,0,0)) for o in loadb('../nearr2').Solids()]
t=a[9]
for f in t.Faces():
 if f.geomType()=='CYLINDER' and f.Area()>4:
  k=f._geomAdaptor().Cylinder();u=k.Axis()
  if abs(u.Direction().Z())>.999 and bb(f)[4]<-573:print('r%5.2f'%k.Radius(),*np.round(u.Location().Coord(),3),*bb(f)[4:])
feet=[o.translate((195,0,0)) for o in c.importers.importStep('14A Front corners.step').val().Solids()]
for x,y in [(169,0),(168,0),(195,19)]:
 for r in [1.47,2.46]:
  u=feet[2].intersect(drill(x,y,-591,-530,r))
  print('axis',x,y,r,[bb(v).tolist() for v in u.Solids()])
for x in [168.01,169.01,195.01]:profile(feet[2],x)
