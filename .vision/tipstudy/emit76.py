from solid76 import *
from shutil import copyfile
def add(a,name,g,c):
 assert g.isValid() and len(g.Solids())==1,name
 a.add(g.Solids()[0],name=name,color=cq.Color(*[i/255 for i in bytes.fromhex(c)]))
def parts76():
 for n,b,c in camera():yield 'EZON '+n,mount(b),c
 for n,b,c in leadparts():
  if n.startswith('Lacing'):continue
  if n=='Lead jacket':b=cyl([4.65,-24.32,20],X,.80,1.85).cut(cyl([4.6,-24.32,20],X,.69,.87))
  yield n,b,c
def export():
 m,t=pickle.load(open('v76/C.pkl','rb'));assert m.is_volume and m.body_count==1
 m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,X));m.apply_translation(-m.bounds[0]);f=out/'76 Red cover.stl';m.export(f)
 q=tm.load(f);print('STL',q.is_volume,q.body_count,q.volume,q.extents,flush=True)
 assert q.is_volume and q.body_count==1
 s=cq.Shape.importBrep('v76/redC.brep').translate(tuple(datum))
 s.exportStep(str(out/'76 Red cover.step'))
 old=out.parent/'DownDraft Bambu/32 DownDraft Bambu - wave cover.step'
 gs=cq.importers.importStep(str(old)).solids().vals()
 print([bb(g).round(2).ravel()for g in gs],flush=True)
 a=cq.Assembly(name='DownDraft Bambu - cover and hardware')
 for p,n in zip([s]+gs[1:],['Bambu - rounded wave cover','Left M3x6 top BHCS','Left M3 top heat-set','Right M3x6 top BHCS','Right M3 top heat-set'],strict=True):
  add(a,n,p,'f00000' if p is s else ('c89a46' if 'heat-set' in n else 'a9b6c2'))
 path=out/'32 DownDraft Bambu - wave cover.step'
 a.export(str(path))
 back=cq.importers.importStep(str(path)).solids().vals()
 print('STEP cover',len(back),[g.isValid()for g in back],flush=True)
 assert all(g.isValid()for g in back)
 a=cq.Assembly(name='76 EZON camera')
 rec=[]
 for k,g,c in parts76():
  add(a,k,g.translate(tuple(datum)),c)
  u,v=g.tessellate(.045 if k.startswith('Flex') else .012,.39 if k.startswith('Flex')else .15)
  rec.append((k,np.array([e.toTuple()for e in u]),np.array(v),c))
 pickle.dump(rec,open('v76/device.pkl','wb'))
 path=out/'76 EZON camera.step';a.export(str(path));bk=cq.importers.importStep(str(path)).solids().vals()
 print('STEP module',len(bk),[g.isValid()for g in bk])
 assert len(bk)==len(rec)and all(g.isValid()for g in bk)
if __name__=='__main__':export()
