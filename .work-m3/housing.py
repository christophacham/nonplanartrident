from parts import *
import itertools,trimesh as tm
d=Path('housing')
root=Path('../outputs/R2 250')
src=(root/'Inside bed cable cover/Source/cover.py').read_text()
ns={'__file__':str(Path('housing/cover.py').resolve())}
exec(src[:src.index('def saddle()')].replace('9,2.7)','9,1.7)').replace('8,2.7)','8,1.7)'),ns)
a=cq.Assembly(name='20F Shared cable housing')
items=[]
def add(n,g,c):
 assert g.isValid() and len(g.Solids())==1,n
 a.add(g,name=n,color=cq.Color(*c))
 items.append((n,g))
for n,g,c in read(root/'V41 Chainless beds/CAD/20F Shared cable housing.step'):
 n=n.split('/')[-1]
 if 'M5' in n:continue
 if 'mount' in n:
  g=ns['bracket']('Upper' in n)
  p=g.rotate((0,0,0),(1,0,0),-90)
  p=p.translate(tuple(-bb(p)[0]))
  file=str(d/(n+' M3.stl'))
  p.exportStl(file,.01,.08,relative=False)
  assert tm.load(file).is_volume
  p.exportStep(str(d/(n+' M3.step')))
 add(n,g,c)
for j,x in enumerate([-273,-248,-307,-262]):
 top=j<2
 y=386 if top else 390
 z=-170 if top else -500
 t=(x,y,z)
 nut=cq.Shape.importBrep('hook/R2-M3.brep').translate((195.000299855,-275.8,233.35)).rotate((0,0,0),(0,0,1),90)
 bolt=cq.Solid.makeCylinder(1.49,10.02,(0,0,-4.8)).fuse(cq.Solid.makeCylinder(2.75,3,(0,0,5.2)))
 bolt=bolt.cut(cq.Workplane('XY',origin=(0,0,6.6)).polygon(6,2.88675).extrude(2).val())
 for n,b,c in [('M3 x 10 SHCS',bolt,(.45,.47,.5)),('M3 slot 6 T-nut',nut,(.56,.6,.66))]:
  if top:b=b.rotate((0,0,0),(1,0,0),180)
  add('20F '+n+' '+str(j+1),b.translate(t),c)
for (n,g),(k,h)in itertools.combinations(items,2):
 if not ('20F' in n or '20F' in k):continue
 if np.any(bb(g)[0]>=bb(h)[1]-.0001) or np.any(bb(h)[0]>=bb(g)[1]-.0001):continue
 v=sum(s.Volume() for s in g.intersect(h).Solids())
 if v>.001:print(n,k,v)
print('parts',len(items))
a.export(str(d/'20F Shared cable housing.step'),write_pcurves=False)
