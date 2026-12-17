from geo import *
import sys
from collections import defaultdict
def hdata():
 h=pieces()
 a=tm.util.concatenate(h['rear']);d=tm.util.concatenate(h['duct']+h['static']+h['frame']+h['back']+h['fl']+h['fr'])
 return wrap(a),wrap(d),wrap(tm.util.concatenate(h['head']+h['beam']+h['gantry']))
def chk():
 poses=np.load('../.working-bed-frame/frames.npz')
 r,o,hh=(poses[k] for k in ['R','O','hh'])
 rear,station,gantry=hdata()
 add=list(assembly());m=wrap(tm.util.concatenate([mesh(g)for n,g,c in add]))
 for i in [0,5371,7111,10800]:
  trsf(m,r[i],o[i]);print('pose',i,dist(m,station),dist(m,gantry),flush=True)
 w=[]
 for i in range(len(r)):
  trsf(m,r[i],o[i]-[0,0,hh[i,2]])
  w.append(dist(m,rear)[0])
  if i%1800==0:print(i,min(w),flush=True)
 print('minimum',min(w),w[0],w[5371],np.argmin(w),sum(d<0.01 for d in w))
 np.save('mmgaps.npy',w)
 if min(w)<.25:
  for j,(n,g,c) in enumerate(add):
   m=wrap(mesh(g));u=[]
   for i in np.where(np.array(w)<.25)[0][::10]:
    trsf(m,r[i],o[i]-[0,0,hh[i,2]]);u.append(dist(m,rear)[0])
   if min(u)<.25:print(n,min(u),flush=True)
if __name__=='__main__':chk()
