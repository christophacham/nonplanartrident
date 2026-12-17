from pathlib import Path
p=Path('clips.py')
s=p.read_text().replace('from route import *','from route import *')
a=s.index(' return bundle(path,')
b=s.index('def harness():')
s=s[:a]+''' # Ease the transition into and out of the upright. The three existing strap anchors below the drive stay in place.
 p1=path[:-2]
 p1[-1]=(-376.8,390,-59)
 w,p,v=wire(p1,[9,9.5,6.2,6.2,5.3,5.3,6.0,5.5,7.])
 def link(a,b):
  u=np.array(a);v=np.array(b);dz=(v[-1]-u[-1])*.42
  return cq.Edge.makeBezier([cq.Vector(*q)for q in [u,u+[0,0,dz],v-[0,0,dz],v]])
 u=(-383.,390.,-83.);v1=(-383.,390.,-195.)
 e=(-373.4,390.1,-221.);f=(-373.4,390.1,-495.)
 line=cq.Edge.makeLine
 c=cq.Wire.assembleEdges(w.Edges()+[link(p1[-1],u),line(u,v1),link(v1,e),line(e,f)])
 return cq.Solid.sweep(cq.Wire.makeCircle(1.6,cq.Vector(*p),cq.Vector(*v)),[],c,True,False),c.Length()
''' +s[b:]
s=s.replace('[-90,-211,-337,-461]','[-97,-186]')
p.write_text(s)
