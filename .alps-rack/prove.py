from service import *
g=cq.importers.importStep(str(out/'CPAP and drive loom.step')).val().Solids()
fork=cq.Shape.importBrep(str(w.parent/'.alps-integration/fork.brep')).translate(tuple(P))
cable=cq.Shape.importBrep(str(cp/'41_20.brep'))
pad=cq.Shape.importBrep(str(cp/'41_15.brep'))
for i,s in enumerate(g[:5]):
 print('to fork',i,s.distance(fork),s.intersect(fork).Volume())
for i in [0,1]:print('rear keep',i,g[i].distance(cable),g[i].intersect(cable).Volume())
for i in [8,12]:print('pad',i,g[i].distance(pad),g[i].intersect(pad).Volume())
