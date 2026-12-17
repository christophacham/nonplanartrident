from guarded import *
from review import assess,setup
setup()
def test(name):
 d=np.load(name+'2.npz');xy,x=d['xy'],d['x'];t=np.loadtxt(name+'2.csv',delimiter=',',skiprows=1);w=np.load(name+'2W.npy')
 t[:,32:35]=w[:,:3];t[:,38]=w[:,3]
 for i,l in enumerate(xy):
  if not(l[1]>=238 and 160<=l[0]<=228):continue
  z=work((l,x[i]));s,alerts=assess((name,i,l,z))
  if s[23:].min()<-.001 or s[32]<.5 or np.max(abs(s[2:5]))>.02:print(name,i,l,s[2:8].round(3),s[32],alerts)
  x[i]=z;t[i]=s
 if name=='upper':print('W-E',t.reshape(9,101,-1)[:,:51,23:].min())
 print(name,'wire min',t[:,32].min(),'errs',np.max(abs(t[:,2:5]),0),'hits',np.sum(t[:,23:].min(1)<0))
 np.savez(name+'3.npz',xy=xy,x=x)
 np.savetxt(name+'3.csv',t,fmt='%.5f',delimiter=',',header=open(name+'2.csv').readline().strip(),comments='')
for name in ['usable','all','upper','raster']:test(name)
