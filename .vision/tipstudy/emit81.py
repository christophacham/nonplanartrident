from ring81 import *
from shutil import copyfile
def add(a,k,s,c):
 assert s.isValid() and len(s.Solids())==1,k
 a.add(s.Solids()[0],name=k,color=cq.Color(*[i/255 for i in bytes.fromhex(c)]))
def chk(path,count):
 gs=cq.importers.importStep(str(path)).solids().vals()
 assert len(gs)==count and all(g.isValid()for g in gs)
 print('verified',path,len(gs),gs[0].Volume(),flush=True);return gs
def ready(g,name):
 assert len(g.Solids())==1 and g.isValid()
 m=mesh(g,.005,.07)
 print(name,m.is_volume,m.body_count,len(m.faces),m.volume,flush=True)
 assert m.is_volume and m.body_count==1
 m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,X));m.apply_translation(-m.bounds[0]);f=dst/(name+'.stl')
 m.export(f);q=tm.load(f);assert q.is_volume and q.body_count==1
 print('Size',name,q.extents,flush=True)
def export():
 g=build();g.exportBrep(str(work/'Cover.brep'));a=cq.Assembly(name='DownDraft Bambu - cover and hardware')
 names=['Bambu - rounded wave cover','Left M3x6 top BHCS','Left M3 top heat-set','Right M3x6 top BHCS','Right M3 top heat-set']
 u=[g]+[cq.Shape.importBrep(str(Path('v78/checksrc')/('32_'+str(i)+'.brep')))for i in range(1,5)]
 for i,k in enumerate(names):add(a,k,u[i].translate(tuple(datum)),'ed311e' if not i else ('a9b6c2' if i%2==1 else 'c89a46'))
 s=dst/'32 DownDraft Bambu - wave cover.step';a.export(str(s));bk=chk(s,5)
 for m,l in zip(bk,u):assert np.max(abs(np.array(m.Center().toTuple())-datum-l.Center().toTuple()))<.001
 g=build(True);g.exportBrep(str(work/'_print.brep'))
 path=dst/'81 Printable cover.step';g.translate(tuple(datum)).exportStep(str(path));chk(path,1)
 ready(g,'81 Faceplate')
 q=g.intersect(box(-12.2,12.2,-34,-8,5,22.34)).clean()
 ready(q,'81 Fit sample')
if __name__=='__main__':export()
