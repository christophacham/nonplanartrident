exec(open('../.daylight/pick.py').read().split('def prep')[0])
scene=tm.collision.CollisionManager()
for j in range(9):
 v,f=tess(cq.Shape.importBrep('../.work-braid/'+str(j)+'.brep'))
 scene.add_object(str(j),tm.Trimesh(v,f,process=False))
for l in (270,158):
 new=make(l);v,f=fuse(new.values());m=tm.Trimesh(v,f,process=False)
 print(l,'Parked',scene.min_distance_single(m,return_name=True),flush=True)
 d=wire[((wire>=v.min(0)-8)&(wire<=v.max(0)+8)).all(1)]
 if l==158:print('short',len(d),tm.proximity.closest_point(m,d)[1].min(),flush=True)
 print('Above x extrusion offset',min(v[:,2])+102)
 for k in 'CEFG':
  p,a,b,fl=cfg[k];p,r,F=project(*axes(p,a,b),np.degrees(2*np.arctan(2.8/fl)))
  lights=np.array([[-390+.82*.41,(165 if l==270 else 102)+x,-65-.57*.41]for x,y in pcb[str(l)]['LED']])
  v=(lights-p)@r.T
  print('direct frustum',k,np.sum(np.all(abs(v[:,:2])<v[:,2:]*F,1)),flush=True)
