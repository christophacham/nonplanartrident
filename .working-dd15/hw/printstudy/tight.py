import os,sys
sys.path.insert(0,os.path.join(os.environ['ROOT'],'outputs/R2 250/Source'))
from study import *
L=parts()
P=sub(L[0][:10]);S=sub(L[0][11::2]);Q=sub(L[0][10::2])
G=[sub(l) for l in L[1:]];A=[sub(l[:1]+l[3:21]) for l in L[1:]]
def tests(t,d,dist=False):
 R,o,dz=config(t,d)
 for g in [P,S,Q]:stepat(g,o[2],R,o[:2])
 for k in range(3):
  for l in [G,A]:stepat(l[k],dz[k])
  for name,u,v in [('plate',G[k],P),('post',G[k],S),('ball',A[k],Q)]:
   if dist:yield gap(u,v),name,k
   elif hit(u,v):yield name,k
if __name__=='__main__':
 vals=[]
 for d in range(360):
  a,b=29,41
  for _ in range(10):
   m=(a+b)/2
   if list(tests(m,d)):b=m
   else:a=m
  vals.append((b,d,list(tests(b,d))))
 print('range',min(vals),max(vals),flush=True)
 for d in [0,45,70,75,90,110,120,150,180,208,225,270,300,330]:
  print(d,vals[d],flush=True)
 t,d,hitlist=min(vals)
 for t in [25,28,29,30,31,32,32.5,33]:
  print('worst',t,sorted(list(tests(t,d,True)))[:4],flush=True)
