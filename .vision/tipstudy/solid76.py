from inner75 import *
from pathlib import Path
out=Path('../../outputs/R2 250/76 One-piece nozzle cover')
out.mkdir(exist_ok=True)
def base():
 # Blend a single tapered hood into the bottom of the original skin.
 rings=[]
 for d,rx,ry in [(-.22,3.58,3.58),(.18,3.92,3.92),(1.6,4.04,4.01),(3.4,4.13,4.03),(6.6,5.31,4.10),(10,8.25,4.40),(13.7,10.1,4.52),(17,10.7,4.52),(21,10.75,4.52)]:
  rings.append(cq.Workplane('XY',origin=(0,0,d)).ellipse(rx,ry).val())
 shell=mount(cq.Solid.makeLoft(rings)).intersect(B([0,LIP+13.68,11],[24,28,21.1]))
 spine=taper(B([.35,-24.64,17.89],[16.8,6.75,7.18],2.16,x=X,n=-Y),-21.05,.5)
 return shell.fuse(spine).clean()
def cavity(code):
 tail=B([0,0,8.55],[5.12,4.12,9.50],.52)
 bore=cylZ(-1,2.97,5.1).fuse(cq.Solid.makeCone(3.31,2.97,.38,(0,0,-.24)),tail)
 if code=='B':
  bore=bore.fuse(B([0,4.8,1.47],[5.90,9.6,5.26]),B([0,4.8,8.45],[5.12,9.6,9.6]))
 if code=='C':
  bore=bore.fuse(B([0,5.1,5.96],[2.45,14.7,10.2],.42,x=X,n=Y))
  for i in [-1,1]:
   # Relieve a socket wall longitudinally. Outer air gap and two opening reliefs.

   bore=bore.fuse(B([i*7.7,0,3.48],[4.35,10.3,8.0],.70,x=Y,n=X))
   for j in [-1,1]:bore=bore.fuse(B([i*6.2,j*1.71,3.41],[.80,10.15,10.4],.39,x=Y,n=X))
   bore=bore.fuse(B([i*3.5,0,-.42],[3.4,3.5,1.82]))
   bore=bore.fuse(B([i*3.235,0,4.94],[1.51,2.85,9.04]))
 return mount(bore)
def spring(i):
 # Plane x,z profile. Rounded lead-in, then short ledge behind the front collar
 a=[(3.39,.49),(3.68,.49),(3.68,9.74),(2.79,9.74),(2.79,3.03),(2.94,2.76),(2.94,2.41),(2.34,2.21),(2.34,1.61)]
 w=cq.Workplane(plane([0,1.27,0],X,-Y)).polyline([(x*i,z)for x,z in a]).close().extrude(2.54)
 return mount(w.edges('|Y').fillet(.105).val())
def design(code):
 shell=base()
 if code=='B':
  for i in [-1,1]:shell=shell.cut(mount(B([i*3.60,4,2.1],[2.3,5,5.1])))
 if code=='A':
  shell=shell.cut(mount(cyl([-6,0,2.7],X,.70,12)))
 shell=shell.cut(cavity(code))
 if code=='C':
  for s in [-1,1]:shell=shell.fuse(spring(s))
 if code=='B':
  for s in [-1,1]:shell=shell.fuse(mount(B([s*3.04,1.20,1.87],[.98,1.75,1.08],.25)))
 shell=shell.cut(B([0,-24.70,20.01],[5.3,3.9,9.56],.88))
 shell=shell.cut(B([6.3,-24.27,21.85],[2.70,5.6,13],1.24,x=Y,n=X)).clean()
 return shell
def mesh(g):
 v,f=g.tessellate(.013,.15);return tm.Trimesh([p.toTuple() for p in v],f)
def test(code):
 from fit import fixed,air,fan,cmap,margin
 from check74 import geocache
 geocache()
 g=design(code)
 print('socket',code,g.isValid(),len(g.Solids()),g.Volume(),flush=True)
 g.exportBrep('v76/'+code+'.brep')
 t=mesh(g);print('mesh',t.is_volume,len(t.split(only_watertight=False)),margin(t),flush=True)
 data=pickle.load(open('preview75/light.pkl','rb'))
 obj={k:tm.Trimesh(v,f,process=False)for k,v,f,c in data if k not in ['Red faceplate','Keeper','Socket']}
 for k,obs in [('CPAP',air),('4010',fan)]:
  test=cmap(({n:v for n,v in fixed.items() if n!='32_0'})|obs)
  print(k,test.min_distance_single(t,return_name=True))
 c=cmap({'sock':t})
 for k,m in obj.items():
  if c.in_collision_single(m):print('Contact',k,c.min_distance_single(m))
 org=cq.Shape.importBrep('../../.working-cpap/32_0.brep')
 r=org.fuse(g,tol=.000001).clean().cut(B([0,LIP-1.93,44],[100,4,110])).clean()
 print('cover',r.isValid(),len(r.Solids()),r.Volume(),flush=True)
 r.exportBrep('v76/red'+code+'.brep')
 m=mesh(r);m.update_faces(m.nondegenerate_faces(height=1e-7));m.update_faces(m.unique_faces());m.remove_unreferenced_vertices();print('plate',m.is_volume,len(m.split(only_watertight=False)))
 pickle.dump((m,t),open('v76/'+code+'.pkl','wb'))
if __name__=='__main__':
 import sys
 test(sys.argv[1])
