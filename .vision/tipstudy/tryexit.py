from cable76 import *
m=existing()
for x in [9.96,10.35,10.6,10.85]:
 for a in [2.5,2.85,3.12]:
  p,r=routing();p[1:3,0]=x+n.datum[0];r[1]=a
  v,_=fil(p,r);v=v[:100]-n.datum
  print(x,a,flush=True);report(v,{k:m[k]for k in ('cover','31_2','31_1','34','35_1')},1.6)
