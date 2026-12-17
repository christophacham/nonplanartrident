from limits import *
from validate import wire
def pieces(c,n):
 return [(v[0],v[1],bvh(v[4])) for v in c if n(v)]
fx=pieces(chassis,lambda v:'/11 R2 gantry' in v[1] and not 157<=v[0]<=271 and v[0] not in (361,362))
parts=[]
for name in wire.graph.nodes_geometry:
 if not name.startswith('01 '):continue
 key=wire.graph[name][1]
 if key.startswith('guide'):continue
 g=wire.geometry[key].copy()
 g.vertices=1000*np.column_stack([g.vertices[:,0],-g.vertices[:,2],g.vertices[:,1]])
 if g.bounds[0,2]<45:parts.append((key,bvh(g)))
found=set()
for i in range(0,731*8,4):
 s=max(0,(i/8-1)*.3)
 t,d,z,x,y,dz,sl=evaluate(s,i*pi/4)
 if test(tool,xy):
  for j,n,q in fx:
   if j in found:continue
   if test(q,tool):
    print(i/8,j,n,'\n',x,y,flush=True)
    for k,b in parts:
     place(b,o=np.array([x-195,y+153.251,-204.809]))
     if test(b,q):print(k,flush=True)
    found.add(j)
