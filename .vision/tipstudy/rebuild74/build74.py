from nozzle74 import *
import trimesh as tm
out=Path(__file__).resolve().parent/'Generated';out.mkdir(exist_ok=True,parents=True)
def add(a,name,g,c):
 assert g.isValid()and len(g.Solids())==1,name
 a.add(g.Solids()[0],name=name,color=cq.Color(*[i/255 for i in bytes.fromhex(c)]))
def kit():
 a=cq.Assembly(name='74 Nozzle camera');ref=cq.Assembly(name='EZON 5mm')
 items=list(parts());records=[]
 for k,g,c in items:
  add(a,k,g.translate(tuple(datum)),c)
  v,f=tess(g);records.append((k,v,f,c))
  if k.startswith('74-'):
   g.exportStep(str(out/(k+'.step')))
   m=tm.Trimesh(v,f)
   m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,X))
   m.apply_translation(-m.bounds[0])
   path=out/(k+'.stl');m.export(path);b=tm.load(path)
   print(k,b.extents.round(2),b.volume,b.is_volume,flush=True)
   assert b.is_volume and len(b.split())==1
 for k,g,c in camera():add(ref,k,g,c)
 pickle.dump(records,open(out/'74.pkl','wb'))
 ref.export(str(out/'EZON 5mm - module.step'))
 path=out/'74 Nozzle camera.step';a.export(str(path))
 v=cq.importers.importStep(str(path)).solids().vals()
 print(len(v),len(items),flush=True)
 assert len(v)==len(items)
 for b,(k,g,c) in zip(v,items):
  assert b.isValid() and abs(g.Volume()-b.Volume())<.01 and np.linalg.norm(np.array(g.Center().toTuple())+datum-b.Center().toTuple())<.001,k
 print('STEP checked')
if __name__=='__main__':kit()
