import numpy as np,cadquery as cq,pickle
from pathlib import Path
from imx import box,tess
for folder,prefix in [('.work-bed-select','h'),('.work-head-select','h')]:
 cache=Path('../'+folder+'/cache')
 mesh=[]
 for i,(name,c) in enumerate(pickle.load(open(cache/'h.pkl','rb'))):
  g=cq.Shape.importBrep(str(cache/f'h{i}.brep'));l,h=box(g)
  if folder=='.work-head-select' and i not in [0,1,9,10]:continue
  if h[0]<-178 or l[0]>-45 or h[1]<280:continue
  print(i,name[-35:],np.round([*l,*h],2),flush=True)
  v,f=tess(g);mesh.append((i,name.split('/')[-1],v,f,c))
  if i==0 and folder=='.work-head-select':
   for z in [-175,-190,-200,-210,-220]:
    m=v[abs(v[:,2]-z)<10]
    if len(m):print('hose',z, np.round([m.min(0),m.max(0)],2))
 pickle.dump(mesh,open('p'+folder[6:]+'.pkl','wb'))
