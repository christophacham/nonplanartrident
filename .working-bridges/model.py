import cadquery as cq, numpy as np, trimesh as tr,sys
from pathlib import Path
from itertools import combinations
ref=Path('../.working-deck-v19')
xy=[(-342,158),(-342,246),(-203,130),(-203,276)]
def bridge():
 b=cq.Solid.makeBox(6.8,8,5.2,(-3.4,-4,-5))
 t=cq.Solid.makeBox(10,4.8,3.6,(-5,-2.4,-2.6))
 b=b.cut(t).clean().Solids()[0]
 for z,r in [(-5.,1.35),(-2.6,.5)]:
  edges=[e for e in b.Edges() if abs(e.Center().z-z)<.001 and abs(e.Center().x)<.001]
  assert len(edges)==2
  b=b.fillet(r,edges).Solids()[0]
 edges=[e for e in b.Edges() if abs(abs(e.Center().x)-3.4)<.001 and e.Center().z<.19]
 b=b.fillet(.6,edges).Solids()[0]
 assert b.isValid()
 return b
def build():
 b=bridge();b.exportBrep('bridge.brep')
 parts=[cq.Shape.importBrep(str(ref/('inserted%d.brep'%i))) for i in range(1,5)]
 delta=b.intersect(cq.Solid.makeBox(20,20,5,(-10,-10,-5))).Volume()
 print('above deck per bridge',delta,flush=True)
 bridges=[b.translate((x,y,-508)) for x,y in xy]
 p=parts[1].fuse(*bridges).clean()
 print('fuse',p.isValid(),len(p.Solids()),p.Volume()-parts[1].Volume(),delta*4)
 assert p.isValid() and len(p.Solids())==1 and abs(p.Volume()-parts[1].Volume()-4*delta)<.002
 parts[1]=p.Solids()[0]
 p.exportBrep('02.brep');p.exportStl('02-local.stl',tolerance=.007,angularTolerance=.11,relative=False)
 kit=cq.Assembly(name='R2 250 - Heat-set deck and cable ties')
 for i,(s,n) in enumerate(zip(parts,['01 Controller and BLDC','02 Power','03 Front corner','04 Rear corner'])):
  kit.add(s,name=n,color=cq.Color(.19,.19,.19))
 file='Heat-set deck - installed.step'
 kit.export(file,write_pcurves=False)
 solids=cq.importers.importStep(file).val().Solids()
 assert len(solids)==4
 for i,f in enumerate(solids):
  print(i+1,'STEP',f.isValid(),f.Volume(),flush=True);assert f.isValid() and abs(f.Volume()-parts[i].Volume())<.5
 for a,b in combinations(parts,2): assert sum(s.Volume() for s in a.intersect(b).Solids())<1e-5
 print('PASS four part fit')
if __name__=='__main__':build()
