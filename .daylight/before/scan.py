exec(open('fit.py').read().split(' R=routes()')[0])
for name,(v,f) in obs.items():
 if (v.min(0)<[-10,380,-500]).all() and (v.max(0)>[-42,350,-521]).all(): print(name[:32],v.min(0).round(1),v.max(0).round(1))
for k,p in segs.items():
 q=pts(p)
 a=q[(q[:,0]>-34)&(q[:,1]>350)&(abs(q[:,2]+504)<4)]
 if len(a):print(k,a.mean(0).round(1))
for k,(v,f) in obs.items():
 if k.startswith('01 Controller') or k.startswith('Right rear corner'):
  for z in [-504,-527]:
   q=tr.Trimesh(v,f,process=True).section([0,0,1],[0,0,z])
   if q:
    for b in q.discrete:
     a=b[(b[:,0]>-40)&(b[:,1]>340)]
     if len(a)>0:print(k[:5],z,a.min(0),a.max(0),a[::max(1,len(a)//6),:2].round(1).tolist())
