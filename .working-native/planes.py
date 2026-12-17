import numpy as np,pickle,trimesh as tr
g=pickle.load(open('obs.pkl','rb'))
for k,y in [('54 housing',50),('54 housing',57),('T f64',340),('T f65',348)]:
 v,f=g[k];m=tr.Trimesh(v,f,process=False);q=m.section([0,1,0],[0,y,0])
 for a in q.discrete:
  print(k,y,a.min(0).round(2),a.max(0).round(2))
