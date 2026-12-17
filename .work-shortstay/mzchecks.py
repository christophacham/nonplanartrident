from probe import *
from check import tri,cm,a
import inspect
scene=cm([x for x in a if x[2]=='bed']+[(n,c,m,'other',g) for n,g,c,m in active() if m=='bed' and not n.startswith('MZ')])
for xq in [-241,-243,-240]:
 for zq in [-300,-302,-298]:
  for yq in [231,234,228,224,237,240]:
   code=inspect.getsource(pair).replace('-241,y+4,-300.0',str(xq)+',y+4,'+str(zq)).replace('231.+3*j',str(yq)+'+2*j')
   ns={};exec(code,ns);solids=[];hits=[]
   for i in [0,1]:
    g=small(ns['pair'](i),.5);solids.append(g);hits+=[scene.in_collision_single(tri(g),return_names=True)[1]]
   if not any(hits) and solids[0].distance(solids[1])>.05:print('GOOD',xq,zq,yq,solids[0].distance(solids[1]),flush=True)
   else:print(xq,zq,yq,hits,flush=True)
