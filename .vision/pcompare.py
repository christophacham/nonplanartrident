from popt import *
exec(Path('faces.py').read_text().split('rays=[project(*cam) for cam in cc]')[1].split('data=[targets')[0])
configs=[cam(*c)for c in setup.values()]+[lens()]
v0,f0=D['fixed'];bare=tri(v0,f0[keep[f0[:,0]]])
values=[]
for spec in scenarios[:3]:
 Q,N,faces=targets(spec,5)
 configure(1,7.6-spec[2],True)
 o=[];angles=[]
 for cfg1 in configs:
  p,r,l=project(*cfg1);o.append(p);d=Q-p;pr=d@r.T
  angles.append(np.all(abs(pr[:,:2])<pr[:,2:]*l,1)&(np.sum(-d*N,1)>0))
 P=np.repeat(o,len(Q),axis=0);V=np.tile(Q,(4,1))-P
 def valid(sc,t=0):return (cast(sc,P-t,V)['tfar']>.99999).reshape(4,-1)
 fixed=valid(bare)&valid(ray.static['kit'])&np.array(angles)
 res=[];beams={}
 for x,y in poses:
  d=[x-125,y-122.451,0];by=[0,d[1],0]
  if y not in beams:beams[y]=valid(ray.static['beam'],by)
  res.append(fixed&beams[y]&valid(ray.static['head'],d))
 res=np.array(res)
 for group,ix in [('E F',[1,2]),('C E F',[0,1,2]),('73 E F',[3,1,2]),('73 C E F',[3,0,1,2])]:
  ok=res[:,ix].any(1)
  row=['%dx%dx%d'%spec[:3],group,*np.round(np.r_[ok.mean(),ok.mean(1).min(),[ok[:,faces==j].mean()for j in range(5)]]*100,2)]
  print(*row,flush=True);values.append(row)
with open(out/'Camera comparison.csv','w')as f:
 w=csv.writer(f);w.writerow(['Centered block mm','Cameras','Mean visible %','Worst visible %','Mean top %','Mean left %','Mean right %','Mean front %','Mean rear %']);w.writerows(values)
