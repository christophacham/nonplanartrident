from imx import *
import trimesh as tm
def add(assembly,k,g,c):
 assert g.isValid() and len(g.Solids())==1,(k,len(g.Solids()))
 assembly.add(g.Solids()[0],name=k,color=cq.Color(*[b/255 for b in bytes.fromhex(c)]))
def printit(n,g,k):
 m=tm.Trimesh(*tess(g))
 if k in ('E','F'):m.apply_transform(tm.transformations.rotation_matrix((-1 if k=='E'else 1)*np.pi*.5,[0,1,0]))
 if k=='C':m.apply_transform(tm.transformations.rotation_matrix(-np.pi/2,[1,0,0]))
 m.apply_translation(-m.bounds[0]);m.export(pr/(n+'.stl'));r=tm.load(pr/(n+'.stl'))
 print(n,r.is_volume,len(r.split()),r.extents.round(3),flush=True)
 assert r.is_volume and len(r.split())==1
cameraA=cq.Assembly(name='IMX415 USB 2.8-12 mm')
for k,g,c in camera():add(cameraA,k,g,c)
cameraA.export(str(out/'IMX415 - camera.step'))
kit=cq.Assembly(name='72 IMX415 CEF')
rec=[];objects=[]
for label in setup:
 parts=list(items(label));a=cq.Assembly(name=label+' IMX415 fixture')
 for name,g,c in parts:
  tag=label+' '+name
  add(kit,tag,g,c);add(a,tag,g,c)
  rec.append((tag,*tess(g),c));objects.append((tag,g))
  if name=='Bracket':
   g.exportStep(str(out/(label+' - bracket.step')))
   printit(label+' - '+{'C':'Rear left','E':'Front left','F':'Front right'}[label],g,label)
 a.export(str(out/(label+' - assembled.step')))
pickle.dump(rec,open('imx.pkl','wb'))
led=cq.importers.importStep(str(out.parent/'70 CEF/70 CEF - cameras and lights.step')).solids().vals()[30:]
fled=[r for r in pickle.load(open('inner.pkl','rb')) if r[0].startswith('L')]
assert len(fled)==len(led)==48
for (k,v,f,c),g in zip(fled,led):
 assert np.max(abs(box(g)-np.array([v.min(0),v.max(0)])))<.05,k
 add(kit,k,g,c)
dest=out/'72 IMX415 CEF.step'
kit.export(str(dest))
print('step',len(rec),flush=True)
back=cq.importers.importStep(str(dest)).solids().vals()
print(len(back),all(g.isValid() for g in back),flush=True)
assert len(back)==len(rec)+48 and all(g.isValid()for g in back)
for g,t in zip(back,[g for name,g in objects]+led):
 assert np.linalg.norm(np.array(g.Center().toTuple())-np.array(t.Center().toTuple()))<.001 and abs(g.Volume()-t.Volume())<.1
for i in [477,479,480]:
 s=cq.Shape.importBrep(f'../.feed43/motion/corner/frame{i}.brep')
 for k,g in objects:
  if (np.minimum(box(s)[1],box(g)[1])-np.maximum(box(s)[0],box(g)[0])).min()<1e-5:continue
  vol=s.intersect(g).Volume()
  if vol>1e-4:print(i,k,vol)
  assert vol<1e-4
print('Valid STEP, interfaces clear',flush=True)
