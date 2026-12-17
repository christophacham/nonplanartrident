import numpy as np,itertools,csv
data=np.load('choices.npz');a=data['arr'];tips=data['tips']
g=np.mgrid[-125:126:5,-125:126:5].T.reshape(-1,2)
mask=np.max(abs(g),1)>30
with open('counts.csv','w') as f:
 w=csv.writer(f);w.writerow(['Station set','Nozzle sightline poses of 48','Two nozzle views of 48','Lowest near level %','Lowest tilt %','Lowest lowered %','Lowest with block %','Mean with block %','Mean 2 views near level %','Mean 2 views with block %'])
 for i in range(1,7):
  for tup in itertools.combinations(range(6),i):
   idx=list(tup);name=''.join('ABCDEF'[j]for j in idx)
   v=a[:,:,idx].sum(2)
   t=tips[:,idx].sum(1);flat=v[:,0];tilt=v[:,1:5];lower=v[:,5];block=v[:,6][:,mask]
   r=[name,int((t>0).sum()),int((t>1).sum())]+np.round(np.array([(flat>0).mean(-1).min(),(tilt>0).mean(-1).min(),(lower>0).mean(-1).min(),(block>0).mean(-1).min(),(block>0).mean(),(flat>1).mean(),(block>1).mean()])*100,2).tolist()
   w.writerow(r)
