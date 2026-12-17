from clearance import *
print(manifest.keys())
for g in ['context','parts']:
 for i,x in enumerate(manifest[g]):
  if g=='context' or i in [1,2,18,19,20,21,22,23,26,27,28,29,44,45,46,58,59,60,67,68,69,70,71,72,73,74,75] or 'nozzle' in str(x).lower():
   try:print(g,i,list(x.values())[0:1] if 'name' not in x else x['name'],np.round(exportmesh(g,i).bounds.ravel(),2),flush=True)
   except:pass
q=source()
for i,k in enumerate(q):
 b=k.BoundingBox()
 print(i,names()[i],np.round([b.xmin-195,b.ymin-155.8,b.zmin+362.45,b.xmax-195,b.ymax-155.8,b.zmax+362.45],3))
