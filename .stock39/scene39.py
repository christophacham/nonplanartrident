from proto import *
import sys
studypath=here.parent/'.study-crossbow'
sys.path.insert(0,str(studypath))
import references as refs
refs.store=studypath/'pieces'
L0=np.linalg.norm(r1-r0)
def springpieces(h):
 # Neutral shape illustration with seats and coils. Eye and wire dimensions nominal.
 length=L0-h*sqrt(2.)
 u=(r1-r0)/L0
 lengthC=length-8
 path=cq.Wire.makeHelix(lengthC/18.,lengthC,2.4)
 body=cq.Solid.sweep(cq.Wire.makeCircle(.2,path.startPoint(),path.tangentAt(0)),[],path,True,True).translate((0,0,4))
 p=cq.Workplane('XZ').moveTo(-1.92,1.44).threePointArc((-2.4,0),(0,-2.4)).threePointArc((1.697056,-1.697056),(2.4,0)).lineTo(2.4,3.80).wire().val()
 eye=cq.Solid.sweep(cq.Wire.makeCircle(.2,p.startPoint(),p.tangentAt(0)),[],p,True,True)
 top=eye.mirror('XY',(0,0,length/2))
 def rot(s):return s.rotate((0,0,0),Y,45).translate(tuple(r0+slide(h)))
 return [(0,'Stationary eye',rot(top),steel),(1,'Slider eye',rot(eye),steel),(2,'Return spring',rot(body),'869AB0')]
def fixedColor(n,c):return {'contact pin':'1BAA9E','shuttle':'C92032','roller':'C9D3DC','station':'303B48'}.get(n,c)
display={'station':'Post bracket and seat','shuttle':'Slide with integral contact pad','contact pin':'Pin 3 x 18','roller':'623 roller 3 x 10 x 4','roller screw':'M3 x 8 roller screw','moving stud':'Lower spring shoulder','pin clamp':'M2 x 8 clamp','spring stud':'Upper spring shoulder'}
def layout(h=0,x=0,y=0,i=0):
 f,m,tr=bodies()
 allitems=[(0,'2020 frame reference',refs.post(),'4B5664')]
 for group,l in enumerate((f,m)):
  for n,s,c in l:allitems.append((group,display.get(n,n),s.translate(tuple(slide(h)))if group else s,fixedColor(n,c)))
 allitems+=springpieces(h)
 lv=S.read('31_50').translate(tuple(delta));pt=tuple(S.pivot+delta)
 lv=lv.rotate(pt,tuple(np.array(pt)+Z),i)
 for group,n,s,c in [(3,'Original upper plate',cap(),'536579'),(4,'Original lever',lv,red),(3,'Lever pivot',refs.ref('49'),steel),(3,'Pivot block section',refs.ref('44').cut(refs.ref('49')).clean(),graph),(5,'Original left duct section',cq.Shape.importBrep(str(here/'sideR.brep')),'475769'),(5,'Original crown section',cq.Shape.importBrep(str(here/'crown.brep')),'64778A')]:
  allitems.append((group,n,s.translate((x,y,0)),c))
 return allitems
def orient39(s):return s.translate((-30,-18,-111)).rotate((0,0,0),Z,180.)
def build():
 f=out/(name39+'.step')
 a=cq.Assembly(name=name39)
 names=[];groups=[]
 for j,(t,n,s,c) in enumerate(layout()):
  g=orient39(s)
  print(j,t,n,g.isValid(),len(g.Solids()),flush=True)
  assert g.isValid()and len(g.Solids())==1
  a.add(g.Solids()[0],name=f'{j+1:02d} '+n,color=cq.Color(*[k/255 for k in bytes.fromhex(c)]))
  names.append([j+1,n,t]);b=bounds(g)
  groups.append([t,*np.round((b[3:]+b[:3])/2,4).tolist()])
 a.export(str(f),write_pcurves=True)
 with open(here/'dims.json','w') as ff:json.dump(groups,ff)
 print('Body groups',groups)
 gs=cq.importers.importStep(str(f)).val().Solids()
 print('reimported',f.stat().st_size,len(gs),[j for j,g in enumerate(gs) if not g.isValid()])
 assert len(gs)==len(names) and all(g.isValid()for g in gs)
if __name__=='__main__':build()
