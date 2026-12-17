from geo import *
d=pickle.load(open('../../../.working-wire-motion/newhead.pkl','rb'))
head=wrap(tm.util.concatenate([tm.Trimesh(*data,process=False)for k,data in d.items() if k!='31_57' and not k.startswith('rail')]))
obs=pieces()
print('head insert',min(v[0][:,2].min() for k,v in d.items()if k!='31_57' and not k.startswith('rail')))
parts=list(assembly());target=wrap(mesh(parts[16][1]))
print('contact',parts[16][0])
plate0=wrap(tm.util.concatenate([mesh(v) for n,v,c in plate()[:10]]))
others=wrap(tm.util.concatenate([mesh(g)for j,(n,g,c)in enumerate(parts) if 'Stylus' not in n]))
v=tm.util.concatenate([mesh(g)for j,(n,g,c)in enumerate(parts) if 'Stylus' in n]);target=wrap(v)
shift=np.array([0,0,-204.809])
for ang in [0,18,20,21,22]:
 r,off,h=placed(ang,270)
 q=r@ball+off; lift=-205.45-q[2]-4.35
 print(ang,'center',q.round(3),'top lift',(lift-.65).round(2),'side lift',lift.round(2),'carriage max',round(h+lift,2))
 trsf(head,np.eye(3),shift+[q[0],q[1],0])
 for m in [plate0,others,target]:trsf(m,r,off+[0,0,lift])
 print('4 sides min open',end=' ')
 for j,(x,y) in enumerate([(1,0),(-1,0),(0,1),(0,-1)]):
  for dx in [8.,6.,4.5,4.2,3.6,3.13,3.0]:
   trsf(head,np.eye(3),shift+[q[0]+x*dx,q[1]+y*dx,0])
   if dist(head,target)[0]<.01:break
  print((round(float(dx),2),dist(head,others)[0],dist(head,plate0)[0]),end=' ')
 print()
 if ang==0:
  for m in [others,target]:trsf(m,r,off+[0,0,65])
  trsf(head,np.eye(3),shift+[q[0],278.25,0]);print('at nominal ymax full lift',dist(head,target),dist(head,others))
