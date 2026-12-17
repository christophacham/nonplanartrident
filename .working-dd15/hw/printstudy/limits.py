from tight import *
for a in [30,32.45,32.7]:
 for d in [72,108]:
  R,o,dz=config(a,d)
  for k in [0,1]:
   if d==72 and k==1 or d==108 and k==0:continue
   plate=[(n,rotate3(g,R,o)) for n,g,c in L[0][:10]]
   hold=[(n,move(g,0,0,dz[k])) for n,g,c in L[k+1]]
   print(a,d,'plate gap',round(next(x[0] for x in tests(a,d,True) if x[1]=='plate' and x[2]==k),4),flush=True)
   for n,g in plate:
    for nm,q in hold[:9]:
     if gap(wrap([g]),wrap([q]))<2:
      print(n,nm,g.distance(q),sum(s.Volume() for s in g.intersect(q).Solids()),flush=True)
