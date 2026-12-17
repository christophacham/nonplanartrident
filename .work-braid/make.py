exec(open('optimise.py').read().split('x=minimize')[0])
def bb(g):return r.bounds(g).reshape(2,3)
import trimesh as tm
out=Path('../outputs/R2 250/42B Braided umbilical');out.mkdir(exist_ok=True)
q1,q2=pts(np.load('fit.npy'))
flex=[bez(q2[::-1]),r.arc(P(t),P(t/2),P(0)),bez(q1[::-1])]
def full(b):
 j,k=fixed(b);return [line(E,F),bez(j),bez(k),line(end,A)]+flex+[line(B,seat)]
ed=full(brentq(lambda y:sum(o.Length()for o in full(y))-910,474,490))
print('Tube',sum(o.Length() for o in ed))
def box(x,y,z,a,b,h,rad=0):
 w=cq.Workplane('XY',origin=(x,y,z)).box(a,b,h)
 return (w.edges('|Z').fillet(rad) if rad else w).val()
def disc(x,y,r,h=6):return cq.Solid.makeCylinder(r,h,(x,y,-h/2))
def soften(g,r=.45):
 g=g.clean().Solids()[0]
 g=cq.Workplane(obj=g).edges('|Z').fillet(r).val()
 return cq.Workplane(obj=g).faces('>Z or <Z').edges().fillet(.25).val().Solids()[0]
def clip():
 g=disc(0,0,6.2).fuse(disc(0,11,4.25),box(0,5.5,0,6,8,6))
 return soften(g.cut(disc(0,0,4.3,9),disc(0,11,2.45,9),box(0,-5,0,6.8,10,9),box(0,16,0,3.45,10,9)))
def anchor():
 g=disc(0,0,6.8,15).fuse(box(0,6.3,0,13.6,12.6,15),box(8.6,10.1,0,30.8,5,15))
 g=g.cut(disc(0,0,4.3,18),box(0,-6,0,6.6,12,18))
 g=cq.Workplane(obj=g.clean().Solids()[0]).edges('|Z').fillet(.6).val()
 g=g.cut(box(0,6.6,0,18,1.9,4.1)).cut(cq.Solid.makeCylinder(2.7,10,(17,6,0),(0,1,0)))
 return g.fuse(box(17,13,0,11,1.4,5.2,.5).cut(cq.Solid.makeCylinder(2.7,10,(17,6,0),(0,1,0)))).clean().Solids()[0]
def printpart(g,name):
 assert g.isValid() and len(g.Solids())==1
 g=g.translate(tuple(-bb(g)[0]));g.exportStep(str(out/(name+'.step')))
 path=out/(name+'.stl');g.exportStl(str(path),.009,.08,relative=False)
 h=tm.load(path);h.update_faces(h.nondegenerate_faces());h.update_faces(h.unique_faces());h.remove_unreferenced_vertices();h.export(path);print(name,h.is_volume,h.body_count,h.extents);assert h.is_volume
C=clip();M=anchor()
printpart(C,'Dual guide - print 3');printpart(M,'Rear saddle - print 1')
kit=[]
def add(n,g,col='d61d28'):
 assert g.isValid() and len(g.Solids())==1,n
 kit.append((n,g.Solids()[0],col))
pos=(-157.6,363.4,-160)
add('01 R2 rear saddle',M.translate(pos))
bolt=cq.Solid.makeCylinder(2.45,10,(-140.6,371,-160),(0,1,0)).fuse(cq.Solid.makeCylinder(4.65,2.75,(-140.6,368.25,-160),(0,1,0)))
bolt=bolt.cut(cq.Workplane('XZ',origin=(-140.6,370.25,-160)).polygon(6,3.4641).extrude(3).val())
add('02 M5 x 10 BHCS',bolt,'6b7178')
nut=cq.Shape.importBrep('../.working-bed-frame/r7323.brep').rotate((0,0,0),(1,0,0),90)
a=bb(nut);print('nut',a)
nut=nut.translate((-140.6-(-371),377.4-a[0,1],-160-a[:,2].mean()))
add('03 M5 slot nut',nut.cut(cq.Solid.makeCylinder(2.52,12,(-140.6,374,-160),(0,1,0))),'919aa2')
for j,deg in enumerate([19,74,130]):
 u=deg*pi/180;tan=np.array([-cos(u),sin(u),0])
 loc=cq.Plane(origin=tuple(P(u)-11*Z),xDir=tuple(np.cross(Z,tan)),normal=tuple(tan)).location
 add('0%d Floating dual guide %d'%(4+j,j+1),C.moved(loc))
sleeve=ca[:4]+[line(ca[4].startPoint().toTuple(),(-157.6,363.4,-172))]
print('braid',sum(e.Length() for e in sleeve))
add('07 Black braid OD8',sweep(sleeve,4,3.12),'222831')
add('08 PTFE 4 x 2.5 - 910 mm',sweep(ed,2,1.25),'4dcbc7')
fil=ed[:-2]+[ed[-2].trim(0,ed[-2].paramAt(1-2.40/ed[-2].Length()))]
add('09 Filament 1.75',sweep(takeoff()+fil,.875).cut(cq.Solid.makeBox(5.,5.,5.,VEC(*(O+np.array([-2.5,-2.5,148.02]))))),'d51725')
a=cq.Assembly(name='42B Dual 4010 - braid and guides')
for i,(n,g,col)in enumerate(kit):
 a.add(g,name=n,color=cq.Color(*(x/255 for x in bytes.fromhex(col))))
 g.exportBrep(str(i)+'.brep')
file=out/'42B Dual 4010 - braid and guides.step'
a.export(str(file),write_pcurves=False)
s=cq.importers.importStep(str(file)).val();print('export',len(s.Solids()),s.isValid())
