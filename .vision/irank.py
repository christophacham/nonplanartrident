exec(open('ivis.py').read().split('def check(')[0])
from itertools import product
def candidates():
 for x,y,z in product([-419,-426,-434,-444,-454,-468,-485],[300,318,330,342,352],[-40,-52,-64,-76,-88,-100,-112]):
  a=round(np.degrees(np.arctan2(-195-x,155.8-y)),1);b=round(np.degrees(np.arctan2(z+246,np.hypot(x+195,y-155.8))),1)
  yield ([x,y,z],a,b,3.5)
 for x,y,z in product([-380,-344,-297,-251],[305,337,372],[70,110,160]):
  a=round(np.degrees(np.arctan2(-195-x,155.8-y)),1);b=round(np.degrees(np.arctan2(z+246,np.hypot(x+195,y-155.8))),1)
  yield ([x,y,z],a,b,3.7)
cs=list(candidates());ps=np.array([p for p,*_ in cs])
qr=[];ns=[]
for s in [scenarios[1],scenarios[2],scenarios[3],scenarios[4]]:
 Q,N,j=targets(s,10);qr.append(Q[j==4]);ns.append((j==4).sum())
grid=np.mgrid[0:251:20,0:251:20].T.reshape(-1,2)
q=np.vstack(qr+[np.c_[grid+[-320,30.8],np.full(len(grid),-205.7)]])
def h(sc,shift=0):
 return (cast(sc,np.repeat(ps-shift,len(q),axis=0),(q-ps[:,None,:]).reshape(-1,3))['tfar']>.99999).reshape(len(ps),-1)
base=h(bare)&h(static['kit'])
for i,c in enumerate(cs):
 p,R,F=project(*cam(*c));v=(q-p)@R.T;base[i]&=np.all(abs(v[:,:2])<=v[:,2:]*F,axis=1)
res=[];t=[];beams={}
for xy in poses[::3]:
 d=np.r_[xy-[125,122.451],0];by=[0,d[1],0]
 if xy[1] not in beams:beams[xy[1]]=h(static['beam'],by)
 m=tri(*mobile(xy));res.append(base&beams[xy[1]]&h(static['head'],d)&h(m))
 tip=np.array([-195.004,153.251,-205.7])+d
 valid=np.ones(len(ps),bool)
 for sc,b in [(bare,0),(static['kit'],0),(static['beam'],by),(static['head'],d),(m,0)]:
  valid&=cast(sc,ps-b,tip-ps)['tfar']>.99999
 t.append(valid)
t=np.sum(t,axis=0);ii=np.split(np.array(res),np.cumsum(ns),axis=2)
for i,(p,a,b,m) in enumerate(cs):
 rows=[round(100*np.mean(f[:,i,:]),2)for f in ii]
 score=round(np.dot(rows,[.34,.16,.22,.18,.1]),2)
 print(score,*p,a,b,*rows,t[i])
