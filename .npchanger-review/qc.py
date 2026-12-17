from check import *
def analyse():
 for k in 'ZMAPE':
  print('**'+k,flush=True)
  c=get(k)
  m=cm(newhead()[:2]);ma=cm(c)
  gap,(n,nn),data=m.min_distance_other(ma,return_names=True,return_data=True)
  print(n,nn,gap,data.point(n),data.point(nn))
  print('cassette vs head');pairs(c,get('head'))
  print('cartridge vs feeder');pairs(c.filtered(lambda n:n in ('Heatsink fan','Seat block','Core','Cartridge spine')),c.filtered(lambda n:'lead' in n))
 print('before and after')
def sweep():
 import pickle
 scene=pickle.load(open(root/'.working-dock/scene.pkl','rb'))
 q=Group([(tag+str(j),c,m.copy().apply_translation([195,0,-Z])) for j,((tag,c),m) in enumerate(scene.items()) if tag in ['Frame','Idler','Post']])
 f=cm(q)
 g=Group([(tag+str(j),c,m.copy().apply_translation([195,-153.251,-Z])) for j,((tag,c),m) in enumerate(scene.items()) if tag in ['Gantry']])
 print('gantry vs newseat',flush=True)
 pairs(g,newhead())
 for v in ['Lift','Tray']:
  y=64 if v=='Lift' else 32
  print('**',v,'fixed equipment vs R2');a=frame(v);pairs(a,q)
  mm=cm(a);l=Group();l.attach(moving(v))
  for i,k in enumerate(codes):
   l.attach(get(k).filtered(lambda n:not n.startswith(('Core','lead'))),[tips[i],0,0],'Cart'+k)
  print('vs head');d=Group();d.attach(get('head'),[0,0,0])
  pairs(d,moving(v))
  print('assembly sweep',flush=True)
  vv=bvh(combine(l));st=bvh(combine(q));ans=[];alt=[]
  for j in np.linspace(0,1,31):
   t=[0,y if v=='Lift' else 32-j*64,j*198 if v=='Lift' else 0]
   ans.append((dist(vv,st,t),j))
   if ans[-1][0]<.1:
    print('hit',j, f.in_collision_single(combine(l),T(t),return_names=True));break
  print('min',min(ans),flush=True)
  for a0 in [0,1]:
   p=[0,y if v=='Lift' else 32-a0*64,a0*198 if v=='Lift' else 0]
   a2=Group();a2.attach(moving(v),p)
   print('bar at',a0);pairs(a2,a)
 print('R2 vs head at corners',flush=True)
 head=combine(get('head'))
 for x in [-125,125]:
  for y in [30.8,101,280.8]:
   print(x,y,f.min_distance_single(head,T([x,y,0]),return_name=True),f.in_collision_single(head,T([x,y,0]),return_names=True))
if __name__=='__main__':analyse();sweep()
