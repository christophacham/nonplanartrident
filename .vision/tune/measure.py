from base import *
exec(Path('faces.py').read_text().split('rays=[project(*cam) for cam in cc]')[1].split('data=[targets')[0])
v,f=D['fixed'];exec("bedcolors="+Path('internalstress.py').read_text().split('bedcolors=')[1].split("static['fixed']")[0]);bare=tri(v,f[keep[f[:,0]]])
for s in scenarios:
 q,n,tag=targets(s,4)
 for x,y,z,a in [(21,362,-203,-134),(25,353,-203.5,-132)]:
  p,r,l=project(*eye(x,y,z,a,3,4.35));o=np.broadcast_to(p,q.shape);d=q-p;pr=d@r.T
  test=np.all(abs(pr[:,:2])<pr[:,2:]*l,1)&((d*n).sum(1)<0)
  ok=test&(cast(bare,o,d)['tfar']>.99999)&(cast(ray.static['kit'],o,d)['tfar']>.99999)
  scores=[]
  for xy in poses:
   sh=np.r_[xy-[125,122.451],0]
   see=ok&(cast(ray.static['head'],o-sh,d)['tfar']>.99999)&(cast(ray.static['beam'],o-[0,sh[1],0],d)['tfar']>.99999)
   scores.append(see)
  print(s,x,np.round(np.mean(scores)*100,2),np.round(np.mean(np.array(scores)[:,tag==0])*100,2),flush=True)
