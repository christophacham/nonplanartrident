from design import *
def get(n,k):return [read(work/(n+str(j))) for j in range(k)]
s=get('shoe',6);d=get('stop',4)
def cm(gr):
 m=tm.collision.CollisionManager()
 for k,v in gr.items():m.add_object(str(k),v)
 return m
M=mesh
allshoe=tm.util.concatenate([M(g) for g in s])
stop=tm.util.concatenate([M(g) for g in d])
duct=tm.load(dwork/'sideR.stl')
H={k:g for k,g in base().items() if not k.startswith('duct') and k not in ['H50','H57','H58','H59','H53']}
H.update({'sideL':duct.copy().apply_scale([-1.,1.,1.]),'sideR':duct,'bridge':tm.load(dwork/'crown.stl')})
H['H50']=M(lever)
T=translation_matrix
def pose(t):
 # distance from contact to beginning of press, negative for approach
 if t<-6:return pos(0,xb+(-6-t),-6),0
 if t<0:return pos(0,xb,t),0
 return pos(t),t
def frame():
 A={};G={}
 for j,name,col,b,m in hw(10):
  if b[0]>-300 or b[2]>-77 or b[5]<-154 or 261<=j<=268:continue
  if 157<=j<=271 or 287<=j<=292 or 334<=j<=346:G[j]=m
  else:A[j]=m
 return A,G
def track(m,p,t):
 data=[]
 for u in t:
  x=m.min_distance_single(p,transform=u[1],return_name=True)
  data.append((x[0],x[1],u[0]))
  if x[0]<-.0001:
   print('HIT',u[0],m.in_collision_single(p,transform=u[1],return_names=True)[1]);break
 print('min',min(data),' start',data[0],' last',data[-1],flush=True)
if __name__=='__main__':
 print('clamp clearance',[(round(lever.distance(g),5),round(lever.intersect(g).Volume(),4)) for g in s])
 for i,comp in enumerate(s):
  for j,other in enumerate(s[i+1:]):
   v=comp.intersect(other).Volume()
   if v>.0001:print('self',i,i+j+1,v)
 print('dock self',[(i,j,round(comp.intersect(other).Volume(),6)) for i,comp in enumerate(d) for j,other in enumerate(d) if i<j])
 head={k:v for k,v in H.items() if k!='H50' and v.bounds[0,0]<-22 and v.bounds[1,2]>72 and v.bounds[0,2]<94}
 angles=[(k,rot(k)) for k in np.linspace(0,angle,77)]
 print('shoe vs head',list(head))
 track(cm(head),allshoe,angles)
 print('shoe vs left')
 track(cm({'left':H['sideL']}),allshoe,angles)
 A,G=frame()
 print('dock vs frame',list(A))
 for i,x in enumerate(d):
  print(i,cm(A).min_distance_single(M(x),return_name=True),cm(A).in_collision_single(M(x),return_names=True),cm({k:v for k,v in A.items() if k!=480}).min_distance_single(M(x),return_name=True))
 pts=[(k,*pose(k)) for k in np.linspace(-26,angle,91)]
 q=[(k,T(p)@rot(a)) for k,p,a in pts]
 print('shoe vs tower')
 track(cm({j:M(x) for j,x in enumerate(d) if j!=1}),allshoe,q)
 print('shoe vs pad')
 track(cm({'pad':M(d[1])}),allshoe,q)
 print('shoe vs frame')
 track(cm(A),allshoe,q)
 print('station vs head')
 track(cm(head),stop,[(k,T(-p)) for k,p,a in pts])
 print('station vs lever')
 track(cm({'lev':H['H50']}),stop,[(k,np.linalg.inv(u)) for k,u in q])
 print('shoe vs gantry')
 if G:
  track(cm(G),allshoe,[(k,T([0,origin[1]-p[1],0])@T(p)@rot(a)) for k,p,a in pts])
  print('dock vs gantry')
  track(cm(G),stop,[(k,T([0,-k,0])) for k in np.linspace(-122.451,127.549,251)])
 print('pad to shoe by angle')
 m=cm({'pad':M(d[1])})
 for k in range(20): print(k,m.min_distance_single(allshoe,transform=T(pos(k))@rot(k)))
