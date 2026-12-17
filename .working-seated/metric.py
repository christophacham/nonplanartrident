import numpy as np, json
a=json.load(open('kit/Source/Controls.json'));ids=[w['id']for w in a['routes']if not w['id'].startswith(('H','M'))and w['id']!='P05']
for f in ['../.working-loom/kit/Source/Inspection paths.json','kit/Source/Inspection paths.json']:
 data=json.load(open(f));gap=[];len2=[]
 for w in data:
  if w['id'] not in ids:continue
  p=np.array(w['points']);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];d=np.arange(.05,s[-1],.1)
  y=np.interp(d,s,p[:,1]);z=np.interp(d,s,p[:,2]);g=-508-z-w['diameter']/2;gap.extend(g[y>=20])
 print(len(ids),len(gap),np.percentile(gap,[50,75,90,95]),np.mean(np.array(gap)>40))
