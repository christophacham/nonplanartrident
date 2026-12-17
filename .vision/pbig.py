from pmodel import *
import imx
hose=cq.Shape.importBrep('../.work-head-select/cache/h0.brep')
motor=cq.Shape.importBrep('../.feed43/motion/corner/frame100.brep')
panel=cq.Shape.importBrep('../.feed43/motion/corner/frame668.brep')
for x,y,z,a,b in [(-107,351,-200,24,1.6),(-123,312,-200,24,1.6),(-148,318,-201,40,2),(-141,319,-200,37,2)]:
 Q=orient(a,b)
 loc=plane([x,y,z],Q[:,0],Q[:,2]).location
 comps=[(name,g.moved(loc)) for name,g,c in imx.camera() if 'stub'not in name]
 m=cq.Compound.makeCompound([v for k,v in comps]);d=box(m)
 print([x,y,z,a,b], np.round(d,1).flatten(),flush=True)
 for n,g in [('panel',panel),('motor',motor),('hose',hose)]:
  v=box(g);vals=[(k,round(vv,1))for k,w in comps if min(np.minimum(v[1],box(w)[1])-np.maximum(v[0],box(w)[0]))>0 and (vv:=g.intersect(w).Volume())>.01]
  print(n,vals[:5],flush=True)
