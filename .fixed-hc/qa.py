from model import *
import fcl
ref,new=pickle.load(open('work.p','rb'))
a=cm(new)
s=cm({k:v for k,v in ref.items()if not str(k).startswith('h')})
for x in a:
 for i in s:
  if fcl.collide(a[x],s[i],fcl.CollisionRequest(),fcl.CollisionResult()): print(x,i,flush=True)
print('HC4',flush=True)
for i,v in cm({k:v for k,v in ref.items()if str(k).startswith('h')}).items():
 for x,t in a.items():
  if fcl.collide(t,v,fcl.CollisionRequest(),fcl.CollisionResult()): print(x,i,flush=True)
