from localfit import *
from math import pi
from itertools import combinations
import json,time,os
start=time.time()
def log(*msg):print('%4.1f'%(time.time()-start),*msg,flush=True)
def volume(o):
 return sum(p.Volume() for p in o.Solids())
def installed(i):return cq.Shape.importBrep('inserted%d.brep'%i)
def screw(cx,cy):
 body=cyl(1.5,-502,-508.14,cx,cy)
 taper=cq.Solid.makeCone(3.36,1.5,1.86,(cx,cy,-500.14),(0,0,-1))
 return body.fuse(taper).clean()
def convert(o,centers):
 # Restore solid material beyond all six corners of the old 5.8 AF recess.
 plugs=[cyl(3.7,-504.25,-508,x,y) for x,y in centers]
 pads=[lip(x,y) for x,y in centers]
 pilots=[cyl(2.2,-503.8,-509.25,x,y) for x,y in centers]
 s=o.fuse(*plugs,*pads).clean().cut(*pilots).clean()
 assert s.isValid() and len(s.Solids())==1
 return s.Solids()[0]
def build():
 parts=deck()
 before=[]
 for i,old in enumerate(parts,1):
  old.exportBrep('v19part%d.brep'%i)
  assert old.isValid()
  o=convert(old,{2:rear,3:front}[i]) if i in [2,3] else old
  log(i,bb(o),o.isValid(),len(o.Solids()),'vol delta',o.Volume()-old.Volume())
  o.exportBrep('inserted%d.brep'%i)
  newcyl,p=scan(o)
  if len(p):assert np.all(p[:,-1]<2.0)
  print(i,'nut pockets',0,'4.4mm seam seats',len([q for q in newcyl if abs(q[4]-2.2)<.0001 and abs(q[2]+509)<.001]),flush=True)
  o.exportStl('cadpart%d.stl'%i,tolerance=.013,angularTolerance=.10,relative=False)
  before.append(o)
def validate():
 a=[installed(i) for i in range(1,5)]
 for (i,f),(j,g) in combinations(enumerate(a,1),2):
  h=f.intersect(g)
  log('pair',i,j,'interference',volume(h))
  assert volume(h)<1e-5
 for k,o,xy in [(2,a[1],middle+rear),(3,a[2],front)]:
  # Positive volume checks of the insert wall, clear bore and M3 shaft.
  collars=[];bores=[];holes=[];zones=[]
  for x,y in xy:
   collars.append(cyl(4.99,-504.001,-508.999,x,y).cut(cyl(2.201,-503.5,-509.6,x,y)))
   bores.append(cyl(2.199,-503.999,-509.01,x,y))
   holes.append(screw(x,y));zones.append(lip(x,y))
  bad=volume(cq.Compound.makeCompound(collars).cut(o))
  block=volume(o.intersect(cq.Compound.makeCompound(bores)))
  log('panel',k,'seats',len(xy),'missing annular support',bad,'blocked',block)
  assert max(bad,block)<1e-5
  for m in a:
   collision=volume(m.intersect(cq.Compound.makeCompound(holes)))
   log('screw envelope',k,collision)
   assert collision<1e-5
 for i,cs in [(2,rear),(3,front)]:
  base=cq.Shape.importBrep('v19part%d.brep'%i)
  for x,y in cs:
   # Ensure a full 12 mm seat foundation at the top of each lap.
   area=cyl(6,-507.91,-508,x,y).cut(cyl(3.6,-507.8,-508.12,x,y))
   assert volume(area.cut(base))<1e-6
   print('continuous foundation',i,x,y,flush=True)
def sample():
 # Crop a real front lap including the neighboring tie wall and original countersink.
 for nm,i in [('A',1),('B',3)]:
  t=installed(i).intersect(cq.Solid.makeBox(36,36,14,(-143,69,-512))).clean()
  log('coupon',nm,bb(t),t.isValid(),len(t.Solids()))
  assert t.isValid() and len(t.Solids())==1
  t.exportStl('joint'+nm+'.stl',tolerance=.01,angularTolerance=.1,relative=False)
def step():
 kit=cq.Assembly(name='R2 250 - Heat-set tie deck')
 for i,n in enumerate(['01 Controller and BLDC','02 Power','03 Front corner','04 Rear corner'],1):
  kit.add(installed(i),name=n,color=cq.Color(.19,.19,.19))
 file='Heat-set deck - installed.step'
 kit.export(file,write_pcurves=False)
 p=cq.importers.importStep(file).val().Solids()
 assert len(p)==4
 for i,f in enumerate(p,1):
  log('STEP',i,bb(f),f.isValid(),f.Volume());assert f.isValid() and abs(f.Volume()-installed(i).Volume())<.5
if __name__=='__main__':
 import sys
 for arg in sys.argv[1:]:
  globals()[arg]()
