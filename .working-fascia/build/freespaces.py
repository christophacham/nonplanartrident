from revprobe import *
for i in [2,3]:
 x=-380 if i==2 else -10.0006
 s=1 if i==2 else -1
 for f in [50,53]:
  for j,p in enumerate(get(f).Solids()):
   a,A,y,Y,z,Z=bb(p)
   if (a<-329 if i==2 else A>-61) and Y>22 and y<366 and z<-520 and Z>-583 and (f!=53 or (j not in [0,1,2,3,5,6,8,9] and j<230)):
    print(i,f,j,bb(p))
