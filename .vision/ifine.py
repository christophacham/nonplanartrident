exec(open('iref.py').read().split('def scan')[0])
def scan():
 for x,y in product(np.arange(-76,-68,.5),[414.5,415,416,417]):
  yield ([x,y,-201],205,13,3.9)
exec(open('iref.py').read().split('yield ([x,y,-201],round(a,1),13,3.4)')[1].split('for i,(p,a,b,foc)')[0])
t=[]
for xy in poses:
 d=np.r_[xy-[125,122.451],0];by=[0,d[1],0]
 tip=np.array([-195.004,153.251,-205.7])+d
 valid=np.ones(len(P),bool)
 for sc,b in [(bare,0),(static['kit'],0),(static['beam'],by),(static['head'],d),(mr,0)]:
  valid&=cast(sc,P-b,tip-P)['tfar']>.99999
 t.append(valid)
t=np.array(t);f=np.load('imxsweep.npz')['tips'][:,2]
for i,(p,a,b,foc) in enumerate(cs):
 _,R,F=project(*cam(p,a,b,foc))
 pr=(q-P[i])@R.T; u=abs(pr[:,:2])*[1.,16/9]/pr[:,2:3]
 m=2.784/u.max(1)
 def perc(a):return round(100*np.mean(a),1)
 ok=s[i]&(m>=foc)
 print(*p,np.sum(t[:,i]|f),np.sum(t[:,i]),perc(ok[:len(Q)]),perc(ok[len(Q):-480]),perc(ok[-480:]))
