import numpy as np
s=np.load('data.npz');keys=list(s['keys']);m=s['mask'];xy=s['coords']
def stats(k):
 a=m[:,[keys.index(x) for x in k.split()]].sum(1)
 f=(a>0).mean(1);print(k,np.round(np.array([min(f),np.mean(f),f[14],(a>=2).mean(),(a>=3).mean()])*100,2),xy[f.argmin()])
for k in keys:stats(k)
for k in ['Roof Front','Front Rear','Front RL','Front LL','Front Left Right','Roof Front Left Right','Roof Front RL','Roof Front RL RR','Roof Front RL RR Left Right','Roof Front LL RL RR','FL2 FR2 Rear','FL2 FR2 RL RR Roof','FL2 FR2 RL RR Roof Left Right','Roof Front Rear Left Right']:stats(k)
