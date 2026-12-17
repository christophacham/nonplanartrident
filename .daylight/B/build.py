from fit import *
import cadquery as cq
from math import sqrt
from itertools import product
from OCP.BRepCheck import BRepCheck_Analyzer
def at(s,h):return (-4+(s+h)/sqrt(2),-5.5+(s-h)/sqrt(2))
def extr(pts,x,l):
 return cq.Workplane('YZ',origin=(x,0,0)).polyline(pts).close().extrude(l).val()
def angled(pts,x,l):return extr([at(*p)for p in pts],x,l)
def cyl(p,r,h,n=(0,0,1)):return cq.Solid.makeCylinder(r,h,tuple(p),tuple(n))
def block(c,d):return cq.Workplane().box(*d).translate(tuple(c)).val()
def save(g,n):
 assert g.isValid() and len(g.Solids())==1,n
 for ext in ['step','stl']:cq.exporters.export(g,str(out/(n+'.'+ext)),tolerance=.025,angularTolerance=.15)
# Continuous groove. Both hooks catch on the chamfer of the opal lens.
rim=[(5.72,0),(5.72,3.23),(6.04,3.71),(6.04,4.10),(5.72,4.32),(5.72,4.6),(6.72,4.6),(6.72,0)]
section=[(-9.45,0),(4.45,0),(4.45,-1.12),(2.35,-1.12),at(6.72,.32)]+[at(*p) for p in rim[-2::-1]]+[at(-s,h) for s,h in rim]+[(-9.45,-9.65)]
carrier=extr(section,-137,274)
lensprofile=[(-5.53,4.88),(5.53,4.88),(5.53,4.15),(5.88,3.98),(5.88,3.79),(5.49,3.46),(5.03,3.46),(4.82,3.98),(-4.82,3.98),(-5.03,3.46),(-5.49,3.46),(-5.88,3.79),(-5.88,3.98),(-5.53,4.15)]
lens=angled(lensprofile,-135.15,270.3)
n=np.array([0,1,-1])/sqrt(2)
pcb0=cq.importers.importStep(str(Path('backup80B')/'80 PCB 270.step')).solids().val()
pcb=pcb0.moved(cq.Plane(origin=(0,*at(0,2)),xDir=(1,0,0),normal=tuple(n)).location)
mounts=json.load(open('pcb.json'))['270']['MountingHole']
parts=[]
for e in [1,-1]:
 tab=cq.Workplane().box(11,10,3.45).edges('|Z').fillet(1.5).translate((e*140.8,1,-1.725)).val()
 # stop for PCB and diffuser. end notch below board for a soldered pair
 cap=angled([(-5.86,-.3),(5.86,-.3),(5.86,4.57),(-5.86,4.57)],135.45 if e==1 else -137,1.55)
 carrier=carrier.fuse(tab,cap).clean()
 carrier=carrier.cut(angled([(-2.32,-4.32),(2.32,-4.32),(2.32,.08),(-2.32,.08)],104 if e==1 else -148,44))
 carrier=carrier.cut(cyl((e*141,0,-5),1.72,6))
 screw=cyl((e*141,0,-3.45),1.48,8).fuse(cyl((e*141,0,-5.12),2.72,1.67))
 parts.append((screw,'Rail screw '+str(e),'8999a4'))
for x,y in mounts:
 p=np.array([x,*at(0,0)])
 carrier=carrier.cut(cyl(p-.01*n,1.275,4.42,-n),cyl(p+.05*n,1.30,.15,-n))
 screw=cyl(p+1.6*n,1.46,5,-n).fuse(cyl(p+1.6*n,2.7,1.65,n))
 parts.append((screw,'Board screw '+str(int(x)),'4f5962'))
carrier=carrier.clean()
print('volumes',carrier.Volume(),lens.Volume(), 'valid',carrier.isValid(),len(carrier.Solids()),flush=True)
# Tap pilots have modeled thread engagement. Keep pilot geometry in print, show nominal thread clearance in assembly.
model=carrier
for x,y in mounts:model=model.cut(cyl(np.array([x,*at(0,0)])+.1*n,1.5,3.55,-n))
for p in [pcb,lens]+[i[0]for i in parts]:print('intersection',model.intersect(p).Volume(),flush=True)
save(carrier,'01 Carrier')
save(lens,'02 Opal lens')
for g,nm in [(carrier,'03 Seat test'),(lens,'04 Lens test')]:save(g.intersect(block((0,0,0),(32,50,50))),nm)
a=cq.Assembly(name='80F Integrated Daylight')
for k,(c,x,u) in rail.items():
 loc=cq.Plane(tuple(c),tuple(x),(0,0,1)).location
 for g,desc,col in [(model,'Carrier','252c32'),(lens,'Frosted lens','fff7d9'),(pcb,'Daylight 270','485662')]+parts:
  a.add(g.moved(loc),name=k+' '+desc,color=cq.Color(*[j/255 for j in bytes.fromhex(col)]))
a.export(str(out/'80F Daylight flush.step'))
