from d16 import *
v=cq.Shape.importBrep('curve16.brep')
c=ref(37)
for t in [c,v,ref(39),ref(41)]:
 print('bounds',np.round(box(t),4),'volume',round(t.Volume(),2))
for t in [mk(36),mk(37)]:
 print('duct',t.bounds.round(3),'vol',t.volume)
print('before/after',round(c.Volume()+ref(39).Volume()+ref(41).Volume(),2),round(v.Volume()+mk(36).volume+mk(37).volume,2),flush=True)
for name,g in [('v4',c),('v16',v)]:
 for f in g.Faces():
  if f.geomType()!='CYLINDER':continue
  a=BRepAdaptor_Surface(f.wrapped).Cylinder()
  if a.Radius()>9 and abs(a.Axis().Direction().Y())>.99: print('fan',name, a.Radius(),box(f).round(4))
 for z in [79,70,52,44,35,28,26,24,22,20,19.445,18,17,16,15.01,14,10,5]:
  p=g.intersect(cq.Face.makePlane(160,160,(0,0,z),(0,0,1)))
  if p.Faces():print(name,z,box(p).round(3)[:4])
