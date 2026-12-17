import numpy as np
sets={'roof':[0,1,2,3,4],'sides':[1,2,5,6],'seven':list(range(7)),'posts':list(range(5))+[7,8],'nine':list(range(9)),'s&f':list(range(7))+[9]}
def test(k,sc):
 d=np.load('illum/s'+str(sc)+k+'.npz')
 a=d['stats'];p=d['mask'];ring=d['ring'];q=d['q'];n=d['n']
 print(k,sc)
 for case,ix in sets.items():
  b=(a[:,ix]>0).sum(1)
  val=a[:,ix].sum(1)
  if sc==2:
   print(case,'hits 1 2 +ring1 +ring2',np.round(100*np.array([(b[p]>=1).mean(),(b[p]>=2).mean(),((b+(ring>0))[p]>=1).mean(),((b+(ring>0))[p]>=2).mean()]),2),'min',np.round(np.min(((b+(ring>0))>=1).sum(1)*0.+(((b+(ring>0))>=1)&p).sum(1)/p.sum(1)),3))
  else:
   g=p.any(1);gg=(b>=2)&g
   print(case,'1 2 fixed camera',np.round(100*np.array([(b>=1).mean(),(b>=2).mean(),*((gg[:,None,:]&p).sum((0,2))/p.sum((0,2)))]),3),'p5:95',round(np.percentile(val,5)/np.percentile(val,95),2))
for k in ('cpap','4010'):
 for sc in [0,1,2]:test(k,sc)
