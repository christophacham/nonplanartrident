from artwork import *
import shutil
np.set_printoptions(suppress=True)
parts=[]
for n in (2,3):
 blank=cq.Shape.importBrep('deck%d.brep'%(n-1)).Solids()[0]
 print('Panel',n,bounds(blank),blank.isValid(),blank.Volume(),flush=True)
 tools=cq.Shape.importBrep('ink%d.brep'%n).Solids()
 zchecked=cq.Workplane('XY').box((62 if n==2 else 116)+.5,(50 if n==2 else 12)+.5,2.999).translate((*(emblem if n==2 else domain)[:2],height-1.5)).val()
 removed=zchecked.cut(blank)
 print('Empty space in backing test (mm3)',removed.Volume(),flush=True)
 assert abs(removed.Volume())<1.e-4
 result=blank.cut(*tools)
 assert result.isValid() and len(result.Solids())==1
 print("normal mass residual",blank.Volume()-result.Volume()-sum(tool.Volume() for tool in tools),flush=True)
 def accurate(s):return cq.Shape.computeMass(s,1e-8)
 residual=accurate(blank)-accurate(result)-sum(accurate(t) for t in tools)
 print("precise mass residual",residual,flush=True)
 assert abs(residual)<10
 for tool in tools:
  assert result.intersect(tool).Volume()<.00001
 restored=result.fuse(*tools).clean();print("restored volume delta",accurate(restored)-accurate(blank),flush=True);assert restored.isValid() and len(restored.Solids())==1 and abs(accurate(restored)-accurate(blank))<.05
 print('Recessed',n,result.Volume(),'inset',blank.Volume()-result.Volume(),flush=True)
 result.Solids()[0].exportBrep('cut%d.brep'%n)
 a=cq.Assembly(name='Panel 0%d - Nonplanar'%n)
 a.add(result.Solids()[0],name='0%d - Black ASA'%n,color=cq.Color(.1,.11,.13))
 for i,tool in enumerate(tools):a.add(tool,name=('Wave' if n==2 else 'Letter')+' %02d'%(i+1),color=(cq.Color(1.,.055,.035) if n==2 else cq.Color(.97,.97,.97)))
 a.export(str(out/('0%d - Nonplanar.step'%n)))
 print('export',n,flush=True)
