from rout import *
P,I,T=fixed()
for k,v in json.load(open('nine.json')).items():X[k]=np.array(v)
P=np.vstack([P]+[rounded(update(k),.18)for k in active if k!='K04'])
I=np.r_[I,np.concatenate([[k]*len(rounded(update(k),.18))for k in active if k!='K04'])]
c=(-147,230,-512)
q=(np.linalg.norm(P-c,axis=1)<14);P=P[q];I=I[q]
for yy in [230,156,168]:
 if yy!=230:continue
 D=[]
 for x in np.arange(-151,-142.5,.2):
  for z in np.arange(-514,-509,.2):
   gap=5
   for y in [227.9,228.9,230,231,232.1]:
    p=[x,y,z]
    gap=min(gap,nearest(p)[0],np.min(np.linalg.norm(P-p,axis=1)-np.array([rad[j]for j in I])))
    if gap<1.1:break
   if gap>1.1:D.append([round(float(v),2)for v in (gap,x,z)])
 print(sorted(D,reverse=True)[:8])
