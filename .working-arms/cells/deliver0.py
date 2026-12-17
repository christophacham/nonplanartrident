from testfit import *
import json,zipfile,trimesh as tr
dst=Path('kit');dst.mkdir(exist_ok=True)
labels=['Front left','Front right','Rear']
def write(g,n):
 print(n,bbox(g),flush=True)
 assert len(g.Solids())==1 and g.isValid()
 g.exportStl(str(dst/n)+'.stl',.012,.09,relative=False)
 m=tr.load(str(dst/n)+'.stl'); assert m.is_volume and m.body_count>=1 and sum(p.volume>0 for p in m.split())==1
 step(g,str(dst/n))
 reread=cq.importers.importStep(str(dst/n)+'.step').val()
 assert len(reread.Solids())==1 and reread.isValid() and abs(g.Volume()-reread.Volume())<.2
def pbox(m):
 b=m.BoundingBox()
 return move(m,-b.xmin,-b.ymin,-b.zmin)
if __name__=='__main__':
 for k in range(3):
  g=cq.Shape.importBrep(f'V{k}.brep')
  write(pbox(g),labels[k]+' arm')
 cg=cap().rotate((0,0,0),(0,1,0),90).rotate((0,0,0),(0,0,1),-90)
 write(pbox(cg),'Short cap x3')
 m=tr.load('kit/Short cap x3.stl')
 t=[(m.copy(),'Short cap '+str(i+1),x,160) for i,x in enumerate([120,170,220])]
 name='Trident R2 - short end caps'
 folder=Path('slicered');folder.mkdir(exist_ok=True)
 src=Path('../../.working-fascia/build/flushprint.py').read_text()
 src=src[src.index('with zipfile.ZipFile'):].replace('rimpack/','../../.working-fascia/build/rimpack/').replace('"extruder" value="1"','"extruder" value="3"')
 from prepare import edit
 exec(src.replace(" objs=''"," edit(d,4,5,0)\n objs=''"))
 L=inputs('V')
 for k,ls in enumerate(L[1:]):
  for j,(n,g,c) in enumerate(ls):
   if j==0:continue
   loc(g,k).exportStl(f'obj{k}_{j}.stl',.015,.12,relative=False)
 for group,angle,heading in [('R2 cellular lift - 15 degrees',15,330),('R2 cellular lift - level',0,0)]:
  ass=cq.Assembly(name=group)
  for i,(n,g,c) in enumerate(placed(L,angle,heading)):
   if 10<=i<=15:c='b77431' if i%2==0 else 'ca984a'
   ass.add(g,name=f'{i+1:03d} '+n,color=cq.Color(*[int(c[k:k+2],16)/255 for k in [0,2,4]]))
   if angle==15:g.exportStl('bed'+str(i)+'.stl',.02,.13,relative=False)
  ass.export(str(dst/(group+'.step')),write_pcurves=False)
  solids=cq.importers.importStep(str(dst/(group+'.step'))).val().Solids()
  assert len(solids)==109
  print(group,len(solids),flush=True)
