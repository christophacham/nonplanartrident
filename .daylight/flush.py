exec(open('../.daylight/pick.py').read().split('def make(l)')[0])
out=Path('../outputs/R2 250/Daylight options')
c2=2**-.5
plate=tess(cq.importers.importStep(str(w/'backup80B/80 PCB 270.step')).val())
rail={'L':([-390,230,-40],[0,-1,0],[1,0,0]),'R':([0,230,-40],[0,1,0],[-1,0,0]),'F':([-169,0,-40],[1,0,0],[0,1,0])}
def railkit(side,cap,length=270):
 center,axis,inside=map(np.array,rail[side]);down=np.array([0,0,-1])
 if length==158:center[1]=102
 def at(s,h):return (-4+(s+h)*c2,5.5+(-s+h)*c2)
 pieces=[]
 def section(nodes,z,l,col):
  g=cq.Workplane('YZ',origin=(z,0,0)).polyline(nodes).close().extrude(l)
  try:g=g.edges('|X').fillet(.21)
  except:pass
  vs,fs=tess(g.val());pieces.append((vs,fs,col))
 dark='202831';rim='343d45'
 a=length/2
 # continuous insulating shoe, top lies on underside of 2020
 section([(-9.3,0),(2,0),at(6,0),at(-6,0),(-9.3,8.8)],-a-2,length+4,dark)
 for s0,s1 in [(-6.55,-5.65),(5.65,6.55)]:
  section([at(s0,0),at(s1,0),at(s1,4.9 if cap else 2.9),at(s0,4.9 if cap else 2.9)],-a-2,length+4,rim)
 for x in [-a-2,a]:
  section([at(-6.45,0),at(6.45,0),at(6.45,4.9 if cap else 2.9),at(-6.45,4.9 if cap else 2.9)],x,2,dark)
 if cap:
  section([at(-5.7,3.9),at(5.7,3.9),at(5.7,4.9),at(-5.7,4.9)],-a,length,'fff7d9')
 else:
  vv,ff=plate if length==270 else L158
  u,b=at(vv[:,1],vv[:,2]+2);pieces.append((np.c_[vv[:,0],u,b],ff,'505862'))
  for x,y in pcb[str(length)]['LED']:
   section([at(-1.75,2.4),at(1.75,2.4),at(1.75,2.55),at(-1.75,2.55)],x-1.4,2.8,'fff2b4')
  for x,y in pcb[str(length)]['MountingHole']:
   h=tm.creation.cylinder(2.58,1.12,sections=24);v=h.vertices;u,b=at(v[:,1],v[:,2]+2.16);pieces.append((np.c_[v[:,0]+x,u,b],h.faces,'131b24'))
 return [(center+v@np.stack((axis,inside,down)),f[:,::-1],col)for v,f,col in pieces]
def installed(rows):
 ray.D['accent']=mesh(rows);ray.scene=ray.static|{'accent':tri(*ray.D['accent'])}
def render(name,view,W,H):
 im=ray.render(view,W,H);im.save(w/(name+'2.png'))
def scene(opt):
 rows=sum([railkit(s,opt) for s in 'LRF'],[]);installed(rows)
 ray.scene.pop('beam');ray.scene.pop('head')
 render('all'+str(opt),([-195,548,-333],[-195,143,-40],69),1500,825)
 render('angled'+str(opt),([-254,100,-105],[-390,148,-42],67),1230,540)
 render('inside'+str(opt),([-195,354,-210],[-195,90,-39],91),1430,840)
for op in (0,1):scene(op)
