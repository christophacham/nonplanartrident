import pickle, numpy as np,json,trimesh as tr
head=pickle.load(open('../.working-wire-motion/newhead.pkl','rb'))
off=np.array([-195.004,153.251,-204.809])
for k,p in json.load(open("last.json")).items():
 if k[:1]!='H':continue
 q=np.array(p[-1])-off
 res=[]
 for j,(v,f)in head.items():
  if np.any(v.min(0)>q+12) or np.any(v.max(0)<q-12):continue
  pt,d,ix=tr.proximity.closest_point_naive(tr.Trimesh(v,f,process=False),np.array([q]))
  res.append((round(d[0],3),j,(pt[0]+off).round(3).tolist()))
 print(k,p[-1],sorted(res)[:2])
