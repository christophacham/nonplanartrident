from validate import *
import validate
for h,low,high in [(.3,11.,18.),(25,18.,27.)]:
 validate.plateH=plateHeight=45.7+h
 values=[]
 for d in range(360):
  a,b=low,high
  for i in range(10):
   m=(a+b)/2
   if printat(m,d):b=m
   else:a=m
  values.append((b,d))
 for t,d in (min(values[:180]), min(values[180:])):
  print(h,t,d,printat(t,d))
  R,o,dz,sl=pose(t,d)
  w=R@(C+[0,0,plateHeight])+o
  rise=(-204.809-.64)-w[2]
  dy=w[1]-153.251
  for i,n,c,b,m in chassis:
   if not (157<=i<=271):continue
   beamPart=bvh(m);place(beamPart,o=np.array([0.,dy,0.]))
   if test(bed,beamPart):
    print(i,n,flush=True)
    for j,_,_,_,g in lift[:16]:
     q=bvh(g);place(q,rise,R,o)
     if test(q,beamPart): print('Touched',j)
print('First at 15',[(d,printat(15,d)) for d in range(0,360,5) if printat(15,d)])
