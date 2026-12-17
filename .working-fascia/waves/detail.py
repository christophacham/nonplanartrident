from inspectw import *
def readb(k):return cq.Shape.importBrep(k+'.brep')
s=readb('400')
for w in sorted(s.Faces(),key=lambda f:f.Area(),reverse=True)[1].innerWires():
 print(bounds(w))
for f in s.Faces():
 b=bounds(f)
 if b[0]==b[1] and b[0]>-362 and b[2]>145 and b[3]<215:print(b,round(f.Area(),4),len(f.Edges()))
s=readb('320')
for f in s.Faces():
 x,u,y,v,z,w=bounds(f)
 if x>-203 and u<-187 and z>-146 and w<-134 and v>124.1:
  print('cover',bounds(f))
  for e in f.Edges():
   a,b,c,d,ee,ff=bounds(e)
   if abs(c-d)<1e-5 and c<124.2:print('edge',e.geomType(),[(round(p.x+195.03363,5),round(p.z+139.0,5)) for p in [e.positionAt(i/4) for i in range(5)]])
