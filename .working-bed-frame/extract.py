from pars import *
import pickle
for i in [6471,6472,6478,6479,7449]:
 print(i,edges[i],line(i),ctx[pds[i]])
 s=ctx[pds[i]]
 print(line(s))
 for x in refs(s)[:1]:
  print(line(x))
  for n in refs(x)[-1:]:
   print(line(n))
   for j in refs(n):
    print(line(j))
for n,(u,v) in edges.items():
 if u in [2548162,2548261,2548262,2548450,2548251] or v in [2548162,2548261,2548262,2548450,2548251] or (b'2020 Drop-in T-nut, M5' in line(n) and n in [7192]):print(n,u,v,line(v).split(b"'")[1].decode())
