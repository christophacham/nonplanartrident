from verify77 import *
t=scene({k:v for k,v in (fixed|air|fan).items()if not k.startswith('32_')})
for y in [-23,-21,-18,-15,-13.5]:
 xs=np.r_[0:23:1];p=np.c_[xs,np.full(len(xs),y),np.full(len(xs),69)]
 a,b=shoot(t,p,p*0+[0,0,1])
 print(y,' '.join([str(round(69+float(i),2)) if i<11 else '-'for i in a]))
for k in ['31_4','31_1']:
 q=cq.Shape.importBrep('../../.working-cpap/'+k+'.brep')
 for f in sorted(q.Faces(),key=lambda f:-f.Area()):
  a=bb(f)
  if a[0,1]<-11 and a[1,2]>70 and f.Area()>30: print(k,a.flatten().round(4))
