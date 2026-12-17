from collar import *
from pm import bad
def cone(m):
 p=m.vertices.copy();p[:,2]+=.64;r=np.hypot(*p[:,:2].T)-.75;ang=np.degrees(np.arctan2(p[:,2],r))
 return [np.min(ang),*(np.min(p[:,2]-r*np.tan(np.radians(a))) for a in [20.15,26.63])]
solid=cq.importers.importStep(str(out/'DD15 - captive front cover.step')).val()
bolts=cq.importers.importStep(str(out/'DD15 - lower screws.step')).val()
print('cad',solid.isValid(),len(solid.Solids()),solid.Volume(),bolts.isValid(),len(bolts.Solids()))
assert solid.isValid() and bolts.isValid()
for b in bolts.Solids():
 print('screw',box(b).round(4), 'clearance', round(b.distance(solid),5))
print('print cone',cone(tm.load('volume.stl')))
def moveThrough(s):
 c=collar(s); n=mk(36 if s<0 else 37); axisD=M(n)
 # the front plate and the duct come together in Y. Also allow lateral insertion from outside.
 p=M(mesh(c))
 for i in [0,1]:
  vec=np.array([s,0,0] if i==0 else [0,1,0])
  samples=[(k,(p.translate(-k*vec)^axisD).volume()) for k in (.01,.05,.1,.25,.35,.5,.75,1,1.5,1.7,2,2.5,3,3.5,4,5,6,7,8,10,12,15)]
  print('through',i,s,max(samples,key=lambda r:r[1]),'other overlaps',[k for k,v in samples if v>1e-6])
 print('through screw')
 a=screw(s)
 for i in [0,2,4,6,8,12]:
  p1=a.translate((0,-i,0));print(i,round(p1.distance(solid),3),round(p1.intersect(solid).Volume(),6))
for s in [-1,1]:moveThrough(s)
