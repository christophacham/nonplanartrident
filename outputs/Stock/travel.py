from test import *
import sys
sys.path.insert(0,'../FullTilt')
from stops import fixed
def vertical():
 L=group()
 for k in range(3):
  o=obj(L[k+1])
  F=wrap(fixed)
  def setter(z):
   setat(o,np.eye(3),[0,0,z])
   return hit(o,F)
  for sign in [-1,1]:
   for z in range(1,240):
    if setter(z*sign):break
   u,w=(z-1)*sign,z*sign
   for _ in range(16):
    m=(u+w)/2
    if setter(m):w=m
    else:u=m
   setter(w+sign*.01)
   r=fcl.CollisionResult()
   fcl.collide(o,F,fcl.CollisionRequest(num_max_contacts=2,enable_contact=True),r)
   print(k,sign,'first collision Z',u,[q.pos for q in r.contacts],flush=True)
if __name__=="__main__":vertical()
