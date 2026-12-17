from rearbuild import *
q=new
for n in [2,3]:
 f=load('hidSk%d'%n);print(n,bb(f))
for i in [1,-1]:
 for x in [21,22,23,24,25,26,29,31,82,85,87,88,90,94]:
  p=rear.intersect(c.Edge.makeLine((-195+i*x,377,-546),(-195+i*x,402,-546)))
  d=[round(k.Length(),1) for k in p.Edges()]
  print(i,x,d)
