from imx import *
rec=pickle.load(open('imx.pkl','rb'))
a=cq.importers.importStep(str(out/'72 IMX415 CEF.step')).solids().vals()
for k in setup:
 for (n,g,c),(tag,v,f,col),b in zip(items(k),[r for r in rec if r[0][0]==k],a['CEF'.index(k)*36:]):
  err=np.max(abs(box(b)-box(g)));dv=abs(b.Volume()-g.Volume())
  if err>.001 or dv>.1:print(k,tag,err,dv,box(b).flatten().round(2),box(g).flatten().round(2),flush=True)
for i in [477,478,480]:
 s=cq.Shape.importBrep(f'../.feed43/motion/corner/frame{i}.brep')
 for (k,*_),g in zip(rec,a):
  if (np.minimum(box(s)[1],box(g)[1])-np.maximum(box(s)[0],box(g)[0])).min()<1e-5:continue
  vol=s.intersect(g).Volume()
  print(i,k,vol,flush=True)
  assert vol<1e-4
print('Valid STEP, interfaces clear',flush=True)
