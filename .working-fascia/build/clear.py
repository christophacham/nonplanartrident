import trimesh as tr,numpy as np
for name in ['w0','w1','w2','w3','wires']:
 m=tr.load('../'+name+'.stl')
 print(name,m.bounds)
 v=m.vertices
 for a in range(-40,13,3):
  q=v[np.abs(v[:,1]-a)<1.5]
  if len(q):print(a, np.round(q[:,0].min(),1),np.round(q[:,0].max(),1),np.round(q[:,2].min(),1),np.round(q[:,2].max(),1))
