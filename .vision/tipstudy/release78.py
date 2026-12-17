from fresh78 import *
def add(a,k,g,c):
 assert g.isValid()and len(g.Solids())==1,k
 a.add(g.Solids()[0],name=k,color=cq.Color(*[b/255 for b in bytes.fromhex(c)]))
def stepcheck(path,n):
 gs=cq.importers.importStep(str(path)).solids().vals()
 print(path.name,len(gs),[round(x.Volume(),3)for x in gs],flush=True)
 assert len(gs)==n and all(x.isValid()for x in gs)
 return gs
def top():
 path=Path('../../outputs/R2 250/76 One-piece nozzle cover/32 DownDraft Bambu - wave cover.step')
 return cq.importers.importStep(str(path)).solids().vals()[1:]
def assembly(g):
 a=cq.Assembly(name='DownDraft Bambu - cover and hardware')
 names=['Bambu - rounded wave cover','Left M3x6 top BHCS','Left M3 top heat-set','Right M3x6 top BHCS','Right M3 top heat-set']
 for k,n in enumerate([g.translate(tuple(datum))]+top()):add(a,names[k],n,'ed311e'if k==0 else ('c89a46' if k%2==0 else 'a9b6c2'))
 for name,s,c in hardware():add(a,'78 '+name,s.translate(tuple(datum)),c)
 path=dst/'32 DownDraft Bambu - wave cover.step'
 a.export(str(path))
 back=stepcheck(path,11)
 assert abs(back[0].Volume()-g.Volume())<.05
 for b_,t in zip(back[1:5],top()):
  assert np.abs(bounds(b_)-bounds(t)).max()<.002
 return a
def ready(s,name):
 m=mesh(s,.007,.105)
 assert m.is_volume and m.body_count==1
 m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,X))
 m.apply_translation(-m.bounds[0]);path=dst/(name+'.stl');m.export(path)
 r=tm.load(path);print(name,r.extents,r.volume,r.is_volume,r.body_count,flush=True)
 assert r.is_volume and r.body_count==1
def prints():
 g=build(True)
 assert g.isValid() and len(g.Solids())==1
 g.exportBrep(str(work/'_print.brep'))
 path=dst/'78 Print master - pre-installation.step'
 g.translate(tuple(datum)).exportStep(str(path));stepcheck(path,1)
 ready(g,'78 Faceplate')
 sample=g.intersect(box(-12.2,12.2,-34,-9,5,22.34)).clean()
 assert len(sample.Solids())==1 and sample.isValid()
 ready(sample,'78 Bench sample')
def drawing():
 strip=cq.Workplane('XY').rect(20.10,6.84).extrude(1.).edges('|Z').fillet(3.10).faces('>Z').workplane().pushPoints([(-span,0),(span,0)]).hole(3.36).val()
 path=dst/'78 Bridge 1mm.step';strip.exportStep(str(path))
 s=stepcheck(path,1)[0]
 assert abs(s.Volume()-list(hardware())[-2][1].Volume())<.0001
 cq.exporters.exportDXF(cq.Workplane('XY').newObject([strip]).section(.5),str(dst/'78 Bridge 1mm.dxf'))
if __name__=='__main__':
 g=cq.Shape.importBrep(str(work/'Cover.brep'))
 drawing();a=assembly(g);prints()
