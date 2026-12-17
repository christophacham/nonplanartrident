import cadquery as cq
from pathlib import Path
where=Path(__file__).resolve().parent
base=where.parents[1]/'outputs/R2 250/ALPS industrial/77 R2 chassis harness.step'
a=cq.Assembly.load(str(base),importType='STEP')
out=cq.Assembly(name='77A R2 four endpoint corrections')
clip={}
def color(c):return bytes(round(q*255) for q in c.toTuple()[:3]).hex()
for b in a.children:
 k=b.name.split()[1]
 if k not in ('A32','Z2','Z3','Z4'):continue
 o,q={'A32':((-220,351,-560),(1,0,0)),'Z2':((-358,57.508,-553.27),(0,1,0)),'Z3':((-195,336.492,-553.27),(0,-1,0)),'Z4':((-32,57.508,-553.27),(0,1,0))}[k]
 o=cq.Vector(*o);q=cq.Vector(*q)
 def tool(h):return cq.Workplane(cq.Plane(origin=o+q*h,normal=q)).rect(12,12).extrude(-6).val()
 old=b.obj.moved(a.loc*b.loc)
 new=old.cut(tool(.102))
 assert new.isValid() and len(new.Solids())==1
 print(b.name,color(b.color),'removed',old.Volume()-new.Volume(),flush=True)
 clip[b.name]=(tool(0),color(b.color),old)
 out.add(new,name=b.name,color=b.color)
path=where/'77A R2 four endpoint corrections.step'
out.export(str(path),write_pcurves=False)
check=cq.Assembly.load(str(path),importType='STEP')
assert len(check.children)==4
for b in check.children:
 obstacle,c,old=clip[b.name]; x=b.obj.moved(check.loc*b.loc)
 distance=x.distance(obstacle);volume=x.intersect(obstacle).Volume()
 print('checked',b.name,'mm',distance,'mm3',volume,flush=True)
 assert x.isValid() and len(x.Solids())==1 and c==color(b.color) and .1019<distance<.1021 and abs(volume)<1e-7
print('PASS',path)
