import re,json,base64,numpy as np,pickle
from pathlib import Path
f=Path('../../outputs/R2 250/Y-frame 120 degree concept/Y120 viewer.html').read_text()
d=json.loads(re.search('<script[^>]*id=data[^>]*>(.*?)</script>',f,re.S)[1])
data=[]
for j,(name,p,f,c,m,k) in enumerate(d):
 v=np.frombuffer(base64.b64decode(p),'f4').reshape(-1,3)
 faces=np.frombuffer(base64.b64decode(f),'u4').reshape(-1,3)
 data.append((name,v,faces,c,m,k))
 if j<5 or m=='bed' or j in [164,165,167,176,177,200,220,245] or 'Carriage' in name:
  print(j,name,c,m,k,v.min(0).round(1),v.max(0).round(1))
pickle.dump(data,open('sense/bed','wb'))
