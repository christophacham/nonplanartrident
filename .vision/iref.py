exec(open("ivis.py").read().split('def check(')[0])
from itertools import product
Q0,N0,j=targets(scenarios[3],5);Q1,N1,j1=targets(scenarios[1],5)
grid=np.mgrid[0:251:10,0:251:10].T.reshape(-1,2)
Q=np.c_[grid+[-320,30.8],np.full(len(grid),-205.7)]
q=np.vstack([Q,Q0[j==4],Q1[j1==4]])
mr=tri(*mobile(np.array([125,125])))
def scan():
 for x,y in product(range(-79,-54,2),[413,417,421,425,430]):
  a=180+np.degrees(np.arctan2(195+x,y-155.8))
  yield ([x,y,-201],round(a,1),13,3.4)
cs=list(scan())
P=np.array([p for p,a,b,h in cs])
def visible(sc,ps,qs):
 return (cast(sc,np.repeat(ps,len(qs),axis=0),(qs-ps[:,None,:]).reshape(-1,3))['tfar']>.99999).reshape(len(ps),-1)
s=visible(bare,P,q)&visible(static['kit'],P,q)&visible(mr,P,q)
for i,(p,a,b,foc) in enumerate(cs):
 _,R,F=project(*cam(p,a,b,foc))
 pr=(q-P[i])@R.T; u=abs(pr[:,:2])*[1.,16/9]/pr[:,2:3]
 m=2.784/u.max(1)
 def perc(a):return round(100*np.mean(a),1)
 t=s[i]&(m>=foc)
 row=[*p,a,b,perc(t[:len(Q)]),perc(t[len(Q):-480]),perc(t[-480:]),min(m[len(Q):-480])]
 print(*row)
