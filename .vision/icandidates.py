from iopt import *
from itertools import product
def screen():
 # obstruction-ray screening
 cs=[]
 for x,y,z in product(range(-114,-77,4),[360,370,380,390,395,410,418],[-198,-202,-205]):
  a=180+np.degrees(np.arctan2(195+x,y-155.8))
  cs.append(([x,y,z],round(a,1),10,3.1))
 for side in [1,-1]:
  for dx,y,z in product([134,149,162],[-56,-82,-110],[-65,-95,-140,-175,-191,-196,-200]):
   a=np.degrees(np.arctan2(dx,155.8-y))
   cs.append(([-195-side*dx,y,z],round(a*side,1),round(np.degrees(np.arctan2(z+250,np.hypot(dx,155.8-y))),1),3.7))
 return cs
cs=screen()
exec(Path('faces.py').read_text().split('rays=[project(*cam) for cam in cc]')[1].split('data=[targets')[0])
v0,f0=D['fixed'];bare=tri(v0,f0[keep[f0[:,0]]])
Q,N,j=targets(scenarios[1],10)
uv=np.mgrid[0:251:12.5,0:251:12.5].T.reshape(-1,2)
g=np.c_[uv+[-320,30.8],np.full(len(uv),-205.72)]
q=np.vstack([Q,g])
def visible(sc,ps,qs):
 return (cast(sc,np.repeat(ps,len(qs),axis=0),(qs-ps[:,None,:]).reshape(-1,3))['tfar']>.99999).reshape(len(ps),-1)
P=np.array([c[0] for c in cs],float)
s=visible(bare,P,q)&visible(static['kit'],P,q)
for i,p in enumerate(P):
 s[i,:len(Q)]&=np.sum((p-Q)*N,1)>0
v3=0;t=[]
for xy in poses:
 d=np.r_[xy-[125,122.451],0];by=[0,d[1],0]
 tip=np.array([-195.004,153.251,-205.7])+d
 valid=np.ones(len(P),bool)
 for sc,b in [(bare,0),(static['kit'],0),(static['beam'],by),(static['head'],d)]:
  valid&=cast(sc,P-b,tip-P)['tfar']>.99999
 t.append(valid)
t=np.array(t)
for i,(p,a,b,foc) in enumerate(cs):
 _,R,F=project(*cam(p,a,b,foc))
 pr=(q-P[i])@R.T; u=abs(pr[:,:2])*[1.,16/9]/pr[:,2:3]
 m=2.784/u.max(1)
 def perc(a):return round(100*np.mean(a),1)
 row=[*p,a,b,t[:,i].sum(),perc(s[i,len(Q):]),round(m[len(Q):].min(),2),*[perc(s[i,:len(Q)][j==k])for k in range(5)],round(m[:len(Q)][s[i,:len(Q)]].min(),2) if s[i,:len(Q)].any()else 0]
 print(*row)
