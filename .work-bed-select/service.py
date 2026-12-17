from verify import *
from route import tube
from OCP.BRepAdaptor import BRepAdaptor_Surface as BS
from OCP.GeomAbs import GeomAbs_Cylinder as CY
X=(1,0,0)
def fixture():
 # Removable offset for level-bed calibration. Existing holes on the right face of the parked mount.
 pts=[(286,-249.65),(311,-249.65),(311,-240),(298,-194),(278,-187),(245,-187),(245,-207),(283,-207),(286,-212)]
 g=cq.Workplane('YZ',origin=(-162,0,0)).polyline(pts).close().extrude(8).edges('|X').fillet(2.6).val()
 for y in [292.5,305.5]:
  g=g.cut(rod((-163,y,-246.4),(-153,y,-246.4),1.75))
 for y in [251.5,264.5]:
  g=g.cut(rod((-163,y,-197),(-156.4,y,-197),2.05)).cut(rod((-163,y,-197),(-161.6,y,-197),2.36))
 # through pocket
 g=g.cut(cq.Workplane('YZ',origin=(-163,293.7,-222)).slot2D(24,6,90).extrude(11).val())
 return g.clean().Solids()[0]
def move(g):
 return g.rotate((-162,299,0),(-162,299,1),180).translate((0,-41,49.4))
def screw(y):
 g=rod((-166,y,-246.4),(-154,y,-246.4),1.47).fuse(rod((-154,y,-246.4),(-151,y,-246.4),2.75))
 return g.cut(cq.Workplane('YZ',origin=(-150.9,y,-246.4)).polygon(6,2.89).extrude(-1.6).val()).Solids()[0]
def service():
 yield 'arm','Level calibration arm',fixture(),'323232'
 for j,y in enumerate((292.5,305.5)):
  yield 'fix'+str(j),'Service M3 x 12',screw(y),'606060'
 for i in (27,30,32,33,49,54,59,65,153,213):
  n,g,c=H[i];yield 'probe'+str(i),name(n),move(g),c
 # Existing plug stays on the loom. The detachable low-voltage extension is bounded by the two plug datums.
 yield 'sock','Jumper socket reference',cq.Workplane('XY',origin=(-153.4,294.3,-253.3)).box(8.2,9,5.5).edges('|Y').fillet(.6).val(),'ededeb'
 for i in [0,1]:
  u=1.27-2.54*i
  v=[(-153.4+u,298.8,-253.3),(-153.4+u,320-5*i,-253.3),(-170.6-u,320-5*i,-253.3),(-170.6-u,320-5*i,-203.9),(-170.6-u,273,-203.9)]
  yield 'lead'+str(i),'Signal extension '+str(i+1),tube(v,.5),'242227' if i else 'f4f3ea'
def check():
 alt=list(service())
 prev=[q for q in moving() if q[0] not in ['h'+str(i) for i in (27,30,32,33,59,65,213)]]
 # Bodies affected by this study. Do not include the rest of the printer in the standalone study.
 for a,n,g,c in alt:
  q=bb(g);print(a,q.ravel().round(3))
  for k,nn,h,cc in prev:
   if k in ("h24","h37","h100","h116","h140","h141","h170","h236"):continue
   b=bb(h,True)
   if (q[0]>=b[1]-.0001).any() or (q[1]<=b[0]+.0001).any():continue
   if k in ('h24','h37','h100','h116','h140','h141','h170','h236'):continue
   v=sum(o.Volume()for o in g.intersect(h).Solids())
   if v>.001:print('clash',a,k,nn,v)
  prev.append((a,n,g,c))
 # Interference screen at approach to the contact ball. No firmware commands.
 refs=pickle.load(open('../.working-wire-motion/newhead.pkl','rb'))
 head=tm.util.concatenate([tm.Trimesh(*v,process=False)for k,v in refs.items() if k!='31_57' and not k.startswith('rail')])
 target=cm([q for q in alt if q[0]=='probe27'])
 rigid=cm([q for q in alt if q[0]!='probe27']+[q for q in prev if q[0] in ('h53','h38','h147','h72','h153','s36','s37')])
 print('tip datum',head.bounds)
 headManager=tm.collision.CollisionManager();headManager.add_object('head',head)
 for dx,dy in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]:
  gap=100
  for z in (np.arange(10,0,-.1) if dx or dy else np.arange(8,4.8,-.01)):
   T=np.eye(4);T[:3,3]=[-170.6+dx*z,258+dy*z,-168+.64+(4.35 if dx or dy else z)]
   headManager.set_transform('head',T);d=target.min_distance_other(headManager)
   gap=min(gap,rigid.min_distance_other(headManager))
   if d<.013:break
  print('contact',dx,dy,z,d,gap)
 # Local fit only. Correlate the original sheet, stock rear and probe.
 final=[q for q in prev if q[0] in ['h53','h61','h72','h93','s36','s37','s38','s188','s189','h153','h29','h76','h38','h34','h49','h54','h77','h82','h79','h87','h98','h99','h51','h104','h160','h172','h173','h90'] or q[0] in [it[0] for it in alt]]
 export(final,'20P R2 calibration fixture - service only')
 arm=fixture().rotate((0,0,0),(0,1,0),90);arm=arm.translate(tuple(-bb(arm)[0]));arm.exportStl('revised/R2 calibration arm - service only.stl',.01,.08,relative=False)
if __name__=='__main__':check()
