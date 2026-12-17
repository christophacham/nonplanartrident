from fit import *
f=refs()
a=loadmesh('mech','alps')
d=pickle.load(open(root/'.working-dock/scene.pkl','rb'))
for k in ['Slide','Gantry','Frame','Idler']:
 z=tm.util.concatenate([m.copy().apply_translation([195.,-153.251 if k in ['Slide','Gantry']else -64,215.45]) for (n,c),m in d.items()if n==k])
 print(k,z.bounds.ravel().round(2),flush=True)
 f[k]=bvh(z)
for name,idx in [('spine',[34]),('yoke',[110,113]),('pcb',[52]),('alps',[32,33])]:f[name]=bvh(combine([a[i] for i in idx]))
for k in keys:
 t=extract(k)
 for r in ([0,180] if k=='Nebula' else [0]):
  m=bvh(t.copy().apply_transform(tm.transformations.rotation_matrix(np.radians(r),[0,0,1])))
  z0=74.5
  print(k,r,{j:round(dist(m,g,[0,0,z0]),3)for j,g in f.items() if j!='alps'},flush=True)
  print('duct',min((dist(m,f['duct'],[x,-y,z0]),x,y)for x in [-60,0,60]for y in range(0,55,3)),flush=True)
  if k=='Nebula' and r==0:
   print('shaft shift',[(i,round(dist(m,f['shaft'],[0,0,z0-i]),2)) for i in range(6)],flush=True)
   for obj in ['Frame','Idler']:
    for x in [0,60,120,-60,-120]:
     print(obj,x,min((dist(m,f[obj],[x,0,z0+j]),j)for j in range(0,199,3)),flush=True)
