from util import *
k=[]
for i,q in enumerate(load(10)):
 x,X,y,Y,z,Z=bb(q)
 if z<-517 and y<26 and X>-370 and x<-20:
  show(i,q); k.append(q)
c.Compound.makeCompound(k).exportBrep('nearr2.brep')
