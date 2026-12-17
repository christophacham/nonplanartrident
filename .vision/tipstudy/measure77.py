from p77 import *
g=cq.Shape.importBrep('v77/CSocket.brep')
for n,m,c in camera():
 if n not in ['Sensor backing','Objective','Ring board','USB controller','Rigid tail PCB']:continue
 u=mount(m)
 ov=g.intersect(u)
 print(n,g.distance(u),ov.Volume(),bb(ov) if ov.Volume()>1e-6 else '',flush=True)
