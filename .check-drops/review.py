from rout import *
from collections import Counter
for k,p in json.load(open(sys.argv[1]+'.json')).items():X[k]=np.array(p)
for k in active:
 a=update(k);p=rounded(a,.1)
 n=int(1.8/.1)
 h=[(g-rad[k],t,q)for q in p[n:-n] if q[2]>=-506 for g,t,pt in [nearest(q)]]
 b=min(h,key=lambda h:h[0])
 print(k,'upper',round(b[0],3),b[1],b[2].round(1),'length',np.linalg.norm(np.diff(p,axis=0),axis=1).sum().round(1),'minr',round(a[1:-1,3].min(),2))
 for tid in ['HX484','HX458','HX485','HX453']:
  c={'HX484':[-155.78,306.1],'HX458':[-58.98,290.87],'HX485':[-54.58,328.97],'HX453':[-296.58,275.63]}[tid]
  d=np.linalg.norm(p[:,:2]-c,axis=1); i=d.argmin()
  if d[i]<6:print('  ',tid,p[i].round(2), 'd',round(d[i],2))
