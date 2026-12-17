from twin import *
from runmesh import exportmesh
def parts():
 h=one(cq.Shape.importBrep('twin.brep'))
 f=fan()
 return [('One-piece duct',h,'#15818B'),('GDSTIME GDB1232',f,'#293745')]
def fasteners():
 # dry-fit clearance envelopes
 a=[]
 for y,z in HOLES:
  a.extend([axial(y,z,-8.2,31.8,1.5),axial(y,z,29.8,31.8,3.5),axial(y,z,31.8,33.45,2.85)])
 for y in FRAME:
  a.extend([vertical(y,-5,3,1.5),vertical(y,3,6,2.75)])
 return a
def gasket():
 return box(-2.4,29.8,5.,65.,191,191.8).cut(box(-.5,27.9,6.3,63.7,190,193))
def color(s):
 return cq.Color(*[int(s[i:i+2],16)/255 for i in (1,3,5)])
def assembly():
 A=cq.Assembly(name='NP250 - Twin 12032')
 L=parts()
 for k,tag in enumerate(['Left','Right']):
  for j,(n,g,c) in enumerate(L):
   A.add(onshape(g,k),name=tag+' '+n,color=color(c))
 A.export('NP250 - Twin 12032.step',mode='default',write_pcurves=False)
 V=2*sum(g.Volume() for n,g,c in L)
 g=cq.importers.importStep('NP250 - Twin 12032.step').val()
 print(bounds(g),len(g.Solids()),g.isValid(),g.Volume(),V,flush=True)
 assert g.isValid() and len(g.Solids())==4 and abs(g.Volume()-V)<.1
 h,f=[g for n,g,c in L]
 cq.exporters.export(printed(h),'Twin 12032 - single.step')
 m=one(cq.importers.importStep('Twin 12032 - single.step').val())
 print(bounds(m),m.Volume())
 assert abs(m.Volume()-h.Volume())<.1
 print('fan',bounds(f),'housing',bounds(h))
 for g in [f,gasket(),*fasteners()]:
  assert abs(g.intersect(h).Volume())<.0001,bounds(g)
 for g in [gasket(),*fasteners()]:
  assert abs(g.intersect(f).Volume())<.0001,bounds(g)
 print('fasteners pass, insert threads excluded')
 for y,z in HOLES:
  assert h.intersect(axial(y,z,-2.41,52,4.)).Volume()<1
  assert f.intersect(axial(y,z,-2.41,52,2.15)).Volume()<.0001
 for y in FRAME:
  assert h.intersect(vertical(y,6.1,55,5)).Volume()<.0001
 print('access passed')
if __name__=='__main__':assembly()
