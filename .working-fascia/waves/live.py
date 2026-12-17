from generate import *
from sys import argv
name=argv[1]
src=Path.home()/('Downloads/R2 Nonplanar waves - '+name+'.step')
s=cq.importers.importStep(str(src)).val()
print(name,len(s.Solids()),s.Volume(),s.isValid(),bounds(s),len(s.Faces()),flush=True)
assert len(s.Solids())==1 and s.isValid()
s=s.Solids()[0]
if name=='right':s=rotator(s)
s.exportBrep('live'+name+'.brep')
p=max([f for f in s.Faces() if abs(bounds(f)[0]+358.6)<.0001 and abs(bounds(f)[1]+358.6)<.0001],key=lambda f:f.Area())
print(name,len(p.innerWires()),p.Area(),bounds(p),flush=True)
loops=[w for w in p.innerWires() if bounds(w)[2]>155 and bounds(w)[3]<207]
assert len(loops)==4
for w in loops:print(name,'wave',bounds(w),round(cq.Face.makeFromWires(w).Area(),4))
bases=[f for f in s.Faces() if abs(bounds(f)[0]+359.6)<.0001 and abs(bounds(f)[1]+359.6)<.0001 and bounds(f)[2]>155 and bounds(f)[3]<207]
print(name,'four recessed floors',len(bases),[bounds(f) for f in bases],flush=True)
assert len(bases)==4
assert len(p.innerWires())==10
assert abs(s.Volume()-read('sample').Volume())<1
if name=='left':
 q=printed(s)
 cq.exporters.export(q,'pack/Nonplanar duct - print twice.step')
 q.exportStl('pack/Nonplanar duct - print twice.stl',tolerance=.008,angularTolerance=.09,relative=False)
 a=tr.load('pack/Nonplanar duct - print twice.stl')
 print('mesh',a.is_volume,a.is_watertight,a.volume,a.bounds,len(a.faces),sum(~a.nondegenerate_faces()),len(a.split(only_watertight=False)))
 assert a.is_volume
s.exportStl('live'+name+'.stl',tolerance=.008,angularTolerance=.09,relative=False)
