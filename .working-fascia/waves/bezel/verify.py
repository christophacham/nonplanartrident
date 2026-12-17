from shape import *
from scipy.spatial import cKDTree
from itertools import combinations
def stepone(part):
 v=cq.importers.importStep(str(next(Path('.').glob('* - '+part+'.step')))).val()
 assert len(v.Solids())==1 and v.isValid(),part
 return v.Solids()[0]
def sig(obj):return np.array([[*f.Center().toTuple(),f.Area()**.5] for f in obj.Faces()])
def diff(a,b):
 assert len(a.Faces())==len(b.Faces())
 print('shape delta',cKDTree(sig(a)).query(sig(b))[0].max())
 assert cKDTree(sig(a)).query(sig(b))[0].max()<.015
def onplate(obj):
 return obj.translate((360.2,-181,369)).rotate((0,0,0),(1,1,1),-120)
allp=cq.Assembly(name='12032 cooling pair')
col=[(50,50,50),(43,44,47),(240,0,0)]+[(38,38,38)]*3
both={}
for hand in ['Left','Right']:
 names=[hand+' '+name for name in ['duct R2','12032 GDSTIME','12032 accent cover','blower M3x40 BHCS 1','blower M3x40 BHCS 2','blower M3x40 BHCS 3']]
 arr=[stepone(n) for n in names]
 for a,n,c in zip(arr,names,col):
  allp.add(a,name=n,color=cq.Color(*[k/255 for k in c]))
 if hand=='Right':arr=[rotator(a) for a in arr]
 both[hand]=arr
 duct,fan,bezel,*screws=arr
 print(hand,bezel.Volume(),bounds(bezel),bezel.distance(duct),[bounds(q)[:2] for q in screws],flush=True)
 assert abs(bezel.Volume()-20134.02717)<.01 and abs(bezel.distance(duct)-1)<.01
 assert abs(bezel.distance(fan))<.001
 assert all(abs(q.distance(bezel))<.001 for q in screws)
 assert all(abs(q.distance(duct)-.55)<.001 for q in screws)
 assert all(abs(q.distance(fan)-.7)<.001 for q in screws)
 passage=cq.Solid.makeCylinder(38,6,(-360.2,181,-368.9),(1,0,0))
 print('inlet gap',bezel.distance(passage))
 assert abs(bezel.distance(passage)-3)<.001
 for a,b in combinations(arr,2):
  assert a.intersect(b).Volume()<1e-5
 if hand=='Left':
  for k,q in [('accent',bezel),('accentscrew',cq.Compound.makeCompound(screws)),('fan',fan)]:
   q.exportStl(k+'.stl',tolerance=.005,angularTolerance=.08,relative=False);q.exportBrep(k+'.brep')
  pr=onplate(bezel)
  print('in print position',bounds(pr))
  cq.exporters.export(pr,'pack/Accent cover - print two.step')
  pr.exportStl('pack/Accent cover - print two.stl',tolerance=.005,angularTolerance=.08,relative=False)
  g=tr.load('pack/Accent cover - print two.stl');print(g.is_volume,g.extents,len(g.split(only_watertight=False)),g.bounds)
  assert g.is_volume and g.is_watertight and np.allclose(g.extents,[128,119.6,2.4])
 print('verified',hand,flush=True)
for a,b in zip(both['Left'],both['Right']):diff(a,b)
allp.export('pack/12032 pair - installed.step',write_pcurves=False)
for f in Path('pack').glob('*.step'):
 o=cq.importers.importStep(str(f)).val()
 print(f,len(o.Solids()),o.isValid())
 assert o.isValid() and len(o.Solids())==(12 if 'installed' in f.name else 1)
