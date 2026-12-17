from make import *
from collections import Counter
codes={}
for i,h in enumerate(hlist()):
 # use a normalized polygon index
 t=np.round(h-h.min(0),3)
 k=tuple(sorted(map(tuple,t)))
 k=next((j for j in codes if len(k)==len(j) and np.max(abs(np.array(k)-np.array(j)))<.004),k)
 if k not in codes:codes[k]=[np.round(h-h.min(0),4).tolist(),[]]
 codes[k][1].append(np.round(h.min(0),4).tolist())
print(len(codes))
for k,(v,g) in codes.items():print(v,g)
