import os,sys
sys.path.insert(0,os.getcwd())
import test as run
from pivot import *
from pathlib import Path
import ezdxf
from scipy.spatial.distance import pdist
from collections import Counter
out=Path('../CarrierQuote')
base=out/'NP250-Q1-10mm-estimate-only'
G=run.group()
orig=G[0][10][1].clean()
def get(x):
 p=x.Center()
 return [p.x,p.y]
# Read centers from original STEP, preserve all original datum positions
source=cq.importers.importStep('Parts/Bed carrier.step').val().clean()
bed=[];rail=[]
for f in source.Faces():
 if f.geomType()=='CYLINDER' and abs(f.BoundingBox().xlen-3)<1e-5 and abs(f.BoundingBox().ylen-3)<1e-5:
  (bed if f.BoundingBox().zlen>6.5 else rail).append(get(f))
assert len(bed)==3 and len(rail)==13
pts=bed+rail
# Outline with no sub-mm jogs, rounded internal corners, no pockets
side=[(9.,176.5),(9.,85.),(100.,-53.5),(125.,-80.),(150.2,-118.65),(138.2,-128.1),(92.,-71.5)]
outer=side+[(-x,y) for x,y in reversed(side)]
inner=[(0.,71.),(-83.,-56.5),(83.,-56.5)]
def profile(poly,rad):
 return cq.Workplane("XY").polyline(poly).close().extrude(10).edges('|Z').fillet(rad)
blank=profile(outer,3).cut(profile(inner,7))
piece=blank.faces('>Z').workplane().pushPoints(pts).hole(2.5)
q=piece.val().Solids()[0]
assert q.isValid() and len(piece.solids().vals())==1
f=piece.faces('>Z').val()
print('bbox',bbox(q),'mass estimate',q.Volume()*.0027,'g')
print('wire lengths',[round(w.Length(),3) for w in f.Wires()])
print('minimum spacing',pdist(pts).min())
print('min edge to hole',min(w.distance(h) for h in f.Wires() if h.Length()<10 for w in f.Wires() if w.Length()>20))
assert len(f.Wires())==18
# verify all three rails run on plate and pads fully covered in projection
for i in range(3):
 p,d=P[i],D[i]
 a,b=ENDS[i]
 seat=at(box(a,b,-4.5,4.5,0,10),p,d)
 ring=disk(MOUNTS[i],5,0,10)
 print('unsupported area for rail and standoff',i,seat.cut(blank.val()).Volume()/10,ring.cut(blank.val()).Volume()/10)
 assert seat.cut(blank.val()).Volume()<.00001 and ring.cut(blank.val()).Volume()<.00001
cq.exporters.export(q,str(base)+'.step')
dxf=str(base)+'.dxf'
cq.exporters.export(cq.Workplane('XY').newObject([f.translate((0,0,-10))]),dxf)
dr=ezdxf.readfile(dxf)
print('dxf',dr.units,Counter(e.dxftype() for e in dr.modelspace()))
assert dr.units==4 and len(dr.audit().errors)==0
circ=[e for e in dr.modelspace() if e.dxftype()=='CIRCLE']
assert len(circ)==16 and all(abs(e.dxf.radius-1.25)<1.e-6 and min(np.linalg.norm(np.array([e.dxf.center.x,e.dxf.center.y])-p) for p in pts)<1e-6 for e in circ)
s=cq.importers.importStep(str(base)+'.step').val()
assert s.isValid() and len(s.Solids())==1 and abs(q.Volume()-s.Volume())<0.001
print('STEP and DXF checked')
for i,(n,g,c) in enumerate(G[0]):
 if i==10:G[0][i]=(n,move(q,[0.,0.,31.]),c)
 if n.startswith('Standoff'):
  xy=get(g)
  G[0][i]=(n,disk(xy,5,41,48).cut(disk(xy,1.75,40,49)),c)
 if i<10:print(n,bbox(g))
print('Overlaps with original bed and heater excluding screw threads')
for i in [0,2,3,4,5,7,9]:
 print(i,G[0][10][1].intersect(G[0][i][1]).Volume())
if __name__=='__main__':
 run.group=lambda:G
 run.check(True)
