from reach import *
import sys
fixeds={i:(n,pack([x])) for x in chassis for i,n,col,b,m in [x] if '/11 R2 gantry' not in n and '16 R2 spool' not in n and b[5]>-490 and b[2]<-170}
def names(t,d,lift=0):
 R,o,dz,sl=pose(t,d);place(bed,lift,R,o)
 return [(i,n.split('/')[-1]) for i,(n,g) in fixeds.items() if test(bed,g)]
def start(d):
 for t in np.arange(15,42,.5):
  if hits(t,d):
   lo,hi=t-.5,t
   for _ in range(11):
    m=(lo+hi)/2
    if hits(m,d):hi=m
    else:lo=m
   return hi,d,hits(hi,d),names(hi,d)
if __name__=='__main__':
 for ang,hd in [(25,70),(30,90),(30,80),(30,300),(35,0),(35,90)]: print(ang,hd,names(ang,hd),flush=True)
 print('coarse',flush=True)
 results=[start(d) for d in range(0,360,2)]
 print('first',min(results),'max',max(results),flush=True)
 for r in results[::5]:print('%.2f'%r[0],*r[1:],flush=True)
