from fit import *
import cadquery as cq
exec(open('B/audit.py').read().split('def rnd')[1].split('if __name__')[0].join(['def rnd','']))
m=cq.Assembly.load(str(out/'80F Daylight flush.step'))
for k,p in routes().items():
 edges=[];point=p[0]
 for j,r in enumerate(rnd(p)[1:-1],1):
  u=p[j-1]-p[j];v=p[j+1]-p[j];u/=np.linalg.norm(u);v/=np.linalg.norm(v);h=np.arccos(u@v)/2
  c=p[j]+(u+v)/np.linalg.norm(u+v)*r/np.sin(h)
  start=p[j]+u*r/np.tan(h);end=p[j]+v*r/np.tan(h)
  mid=c+(p[j]-c)/np.linalg.norm(p[j]-c)*r
  edges+=[cq.Edge.makeLine(tuple(point),tuple(start)),cq.Edge.makeThreePointArc(tuple(start),tuple(mid),tuple(end))]
  point=end
 edges.append(cq.Edge.makeLine(tuple(point),tuple(p[-1])))
 path=cq.Wire.assembleEdges(edges)
 g=cq.Workplane(cq.Plane(tuple(p[0]),normal=tuple(p[1]-p[0]))).circle(.6).sweep(path).val()
 assert g.isValid()
 print(k,path.Length());m.add(g,name=k,color=cq.Color(.89,.09,.1) if k.endswith('P') else cq.Color(.1,.1,.12))
m.export(str(out/'80F Wired assembly.step'))
g=cq.importers.importStep(str(out/'80F Wired assembly.step')).solids().vals()
print(len(g),all(s.isValid()for s in g))
