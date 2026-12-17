import numpy as np,itertools,csv
f=np.load('faces.npz');a=f['mask'];m=f['face'];ids=f['ids'];ang=f['angles'];tip=np.load('choices.npz')['tips']
with open('surface.csv','w') as out:
 w=csv.writer(out);w.writerow(['Set','Nozzle poses out of 48','Visible %','Useful %','Seen by two or more %','Worst pose %','Top %','Left %','Right %','Front %','Rear %','Low angle only %','Minimum mean across five cases %'])
 for i in range(1,7):
  for ix in itertools.combinations(range(6),i):
   idx=list(ix);nm=''.join('ABCDEF'[j]for j in idx)
   real=(a[:,idx]&(ang[idx]>0)).any(1)
   v=(a[:,idx]&(ang[idx]>np.sin(np.radians(15)))).sum(1)
   use=v>0
   means=[use[:,ids==j].mean()for j in range(5)]
   single=[use[:,m==j].mean()for j in range(5)]
   r=[nm,int(tip[:,idx].any(1).sum()),*np.round(100*np.array([real.mean(),use.mean(),(v>=2).mean(),min(use[:,ids==j].mean(1).min()for j in range(5)),*single,real.mean()-use.mean(),min(means)]),2)]
   w.writerow(r)
