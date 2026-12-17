from revprobe import *
for i in [2,3]:
 x=-380 if i==2 else -10.0006;s=1 if i==2 else -1
 for n in [50,51,53]:
  solids0=get(n).Solids()
  for j,p in enumerate(solids0):
   a,A,y,Y,z,Z=bb(p)
   if (a<-352 if i==2 else A>-38) and Y>40 and y<350 and z<-520 and Z>-585 and n!=51 and (n!=53 or j>=10 and j<230):
    for depth in [.8,1.6,28]:
     obj=c.Solid.makeBox(depth,300,60,(min(x,x+s*depth),45,-582))
     k=p.intersect(obj);print(i,n,j,depth,solids(k)[:6],flush=True)
