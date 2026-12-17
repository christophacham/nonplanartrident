from layout import *
import sys
def against(s,q,label):
 x,X,y,Y,z,Z=bb(q)
 if z>-519 or y>10.1 or X<-370 or x>-20:return
 v=s.intersect(q).Solids()
 for l in v:
  if l.Volume()>0.0001: show(label,l)
if __name__=='__main__':
 s=load(51)[0] if len(sys.argv)==1 else c.Shape.importBrep(sys.argv[1]).translate((-195,0,0))
 for i,q in enumerate(c.Shape.importBrep('nearr2.brep').Solids()):
  against(s,q,i)
