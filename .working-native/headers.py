import pickle,numpy as np,trimesh as tr
q=pickle.load(open('../.working-wire-motion/newhead.pkl','rb'))
for k in ['35_5','35_8']:
 v,f=q[k];v+=np.array([-195.004,153.251,-204.809]);print(k,v.min(0),v.max(0));m=tr.Trimesh(v,f)
 for y in [213,212.72,212,211]:
  s=m.section([0,1,0],[0,y,0])
  if s:
   for p in s.discrete[:3]:print(y,p.min(0).round(3),p.max(0).round(3))
