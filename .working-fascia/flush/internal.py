from inspectbase import *
import trimesh as tr
from pathlib import Path
a=near()
p=Path('../../outputs/R2 250/Front skirt proposal')
p.mkdir(exist_ok=True,parents=True)
footasm=c.Assembly(name='Front corners')
for i,j in [(14,2),(9,3)]:
 s=c.Shape.importBrep('foot%d.brep'%i)
 label='Left' if i==14 else 'Right'
 footasm.add(s.translate((-195,0,0)),name=label+' front corner',color=c.Color(.13,.145,.16))
 print(label,s.isValid(),len(s.Solids()))
 for ix,u in list(enumerate(a))+[(20,c.Shape.importBrep(str(j)+'.brep'))]:
  if i==ix:continue
  if s.BoundingBox().isInside(u.BoundingBox()):continue
  T=s.intersect(u)
  if T.Solids():
   print('Intersection',i,ix,round(T.Volume(),4),bb(T))
footasm.export(str(p/'Front corners - concept.step'))
re=c.importers.importStep(str(p/'Front corners - concept.step')).val()
print('recheck',re.isValid(),len(re.Solids()),bb(re))
b=c.Shape.importBrep('../black.brep')
sides={'cable tray':block(-138,-100,8,42,-577,-569),'saddle':block(-70,-57,-32,0,-581,-559),'lead bridge':block(-100.5,-97.5,-29,2.5,-579.7,-567.8)}
g=[(k,tr.load(k+'.stl')) for k in ['sweep','closed','newbody']]
for name,t in sides.items():
 sh=b.intersect(t)
 print('shape',name,bb(sh),sh.Volume())
 mesh(sh,name)
 m=tr.collision.CollisionManager()
 m.add_object(name,tr.load(name+'.stl'))
 for k,s in g:
  print(name,k,m.min_distance_single(s))
