import numpy as np, trimesh as tm,pickle,json
center=np.array(json.load(open('centers.json')))
p=np.concatenate([np.linspace(a,b,max(3,int(np.linalg.norm(b-a)*6))) for a,b in zip(center,center[1:])])
cad=np.stack([p[:,0]-195,195-p[:,2],p[:,1]-300],axis=-1)
for k in ['10','41']:
 for i,n,c,b,m in pickle.load(open('../../'+k+'.pkl','rb')):
  if k=='10' and not(i in (668,686) or b[1]>365 and b[0]<-99 and b[3]>-211 and b[5]>-100):continue
  if k=='41' and i!=22:continue
  q=cad[np.all((cad>=b[:3]-5)&(cad<=b[3:]+5),axis=1)]
  if not len(q):continue
  _,ds,_=tm.proximity.closest_point(m,q)
  print(k,i,'min radial clearance after 4mm',round(np.min(ds)-2,4),'near',q[np.argmin(ds)].round(3))
