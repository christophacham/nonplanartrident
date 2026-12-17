from arm import *
for k in 'EGFC':
 p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
 rail={'C':479,'E':480,'F':477,'G':478}[k]
 frame=cq.Shape.importBrep('../../.feed43/motion/corner/frame%d.brep'%rail);lat=np.cross(n,Z)
 def pair(x):return np.array([(x-a)@lat,(x-a)@n])
 print(k,'frame',box(frame).round(7),flush=True)
 for ed in frame.Edges():
  m=ed.BoundingBox()
  if m.zmin< -21:continue
  v=np.array([pair(np.array(ed.positionAt(q).toTuple())) for q in [0,.5,1]])
  if max(v[:,1])<-.1:continue
  if k in 'EG':print(ed.geomType(),np.round(v,6).ravel())
 for geo in [cq.Shape.importBrep('r6/'+k+'.brep'),cq.importers.importStep('r6/'+k+'.step').val()]:
  v=geo.intersect(frame)
  print('overlap',k,v.Volume(),[box(q).round(4).tolist() for q in v.Solids()][:7],flush=True)
