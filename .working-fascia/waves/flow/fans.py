from generate import *
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.GeomAbs import GeomAbs_Cylinder
for name in ['left','right']:
 s=read('live'+name)
 fan=cq.importers.importStep(str(next(Path('.').glob('* - '+name.title()+' 12032 GDSTIME.step')))).val().Solids()[0]
 if name=='right':fan=rotator(fan)
 print(name,fan.isValid(),bounds(fan),fan.Volume(),flush=True)
 if name=='left':
  fan.exportStl('intake.stl',tolerance=.01,angularTolerance=.075,relative=False)
 def axes(v,r):
  for f in v.Faces():
   ad=BRepAdaptor_Surface(f.wrapped)
   if ad.GetType()!=GeomAbs_Cylinder:continue
   c=ad.Cylinder()
   if abs(c.Axis().Direction().X())<.999 or abs(c.Radius()-r)>.001:continue
   yield tuple(np.round([c.Location().Y(),c.Location().Z()],4))
 a=set(axes(s,2.05));b=set(axes(fan,2.2))
 print(name,'pilot',sorted(a),'matching fan holes',sorted(a&b),flush=True)
 assert len(a&b)==3
 for y,z in sorted(a):
  shaft=cq.Solid.makeCylinder(1.5,40.,(-358.2,y,z),(-1,0,0))
  spacer=cq.Solid.makeCylinder(3.5,2.,(-358.2,y,z),(-1,0,0))
  head=cq.Solid.makeCylinder(3.,1.65,(-358.2,y,z),(1,0,0))
  for k in [shaft,spacer,head]:
   assert k.intersect(s).Volume()<1e-6
   assert k.intersect(fan).Volume()<1e-6
 print('clear nominal paths, both clearances okay',name,flush=True)
