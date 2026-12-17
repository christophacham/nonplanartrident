from geo import *
from opt import *
from time import time
from base import mesh
k=unused()
d=list(assembly())
def T(parts):
 return wrap(tm.util.concatenate([mesh(i)for i in parts]))
M=T(k);W=T([g for n,g,c in d])
print('wago to mount',dist(W,M))
for n,v,col in material()+plate():
 if n=='G centre 2020 x 210':continue
 b=bounds(v)
 if (b[0]>[-140,263,-260]).any()or(b[1]<[-230,62,-335]).any():continue
 g=wrap(mesh(v));q=dist(M,g)
 if q[0]<10:print(n, q,flush=True)
