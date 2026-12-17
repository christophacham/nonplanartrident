from zem import *
import trimesh as tm
from trimesh.collision import CollisionManager
def add(assembly,k,g,c):
 assert g.isValid() and len(g.Solids())==1,(k,len(g.Solids()))
 assembly.add(g.Solids()[0],name=k,color=cq.Color(*[b/255 for b in bytes.fromhex(c)]))
def printit(n,g,k=None):
 m=tm.Trimesh(*tess(g))
 if k in ('E','F'):m.apply_transform(tm.transformations.rotation_matrix((-1 if k=='E'else 1)*np.pi*.5,[0,1,0]))
 if k=='C':m.apply_transform(tm.transformations.rotation_matrix(np.pi,[1,0,0]))
 m.apply_translation(-m.bounds[0]);m.export(pr/(n+'.stl'));r=tm.load(pr/(n+'.stl'))
 print(n,r.is_volume,len(r.split()),r.extents.round(3),flush=True)
 assert r.is_volume and len(r.split())==1
cameraA=cq.Assembly(name='ZEMNIO short 2MP reference')
for k,g,c in camera():add(cameraA,k,g,c)
cameraA.export(str(out/'ZEMNIO 1080p - camera reference.step'))
kit=cq.Assembly(name='71 ZEMNIO CEF')
rec=[];objects=[]
for label in xyz:
 items=list(meshes(label));a=cq.Assembly(name=label+' 2MP fixture')
 for name,g,c in items:
  tag=label+' '+name
  add(kit,tag,g,c);add(a,tag,g,c)
  rec.append((tag,*tess(g),c));objects.append((tag,g))
  if name=='Mount':printit(label+' - '+{'C':'Rear crossrail','E':'Left upright','F':'Right upright'}[label],g,label)
 a.export(str(out/(label+' - assembled.step')))
printit('Retainer - print three',keeper())
# Datum-only equivalent housing check. Use before rail assembly.
printit('Fit coupon - socket',cutgate(web()))
pickle.dump(rec,open('zem.pkl','wb'))
led=cq.importers.importStep(str(out.parent/'70 CEF/70 CEF - cameras and lights.step')).solids().vals()[30:]
fled=[r for r in pickle.load(open('inner.pkl','rb')) if r[0].startswith('L')]
assert len(fled)==len(led)==48
for (k,v,f,c),g in zip(fled,led):
 assert np.max(abs(box(g)-np.array([v.min(0),v.max(0)])))<.05,k
 add(kit,k,g,c)
dest=out/'71 ZEMNIO CEF.step'
kit.export(str(dest))
back=cq.importers.importStep(str(dest)).solids().vals()
print(len(back),all(g.isValid() for g in back),flush=True)
assert len(back)==87 and all(g.isValid()for g in back)
for g,t in zip(back,[g for name,g in objects]+led):
 if np.max(abs(box(g)-box(t)))>.001 or abs(g.Volume()-t.Volume())>.1:print("delta",box(g).round(3),box(t).round(3),g.Volume(),t.Volume())
for i in [273,477,480]:
 s=cq.Shape.importBrep(f'../.feed43/motion/corner/frame{i}.brep')
 for k,g in objects:
  if (np.minimum(box(s)[1],box(g)[1])-np.maximum(box(s)[0],box(g)[0])).min()<1e-5:continue
  vol=s.intersect(g).Volume()
  if vol>1e-4:print(i,k,vol)
  assert vol<1e-4
print('Valid STEP, interfaces clear',flush=True)
