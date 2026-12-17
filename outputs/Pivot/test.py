import sys
from pivot import *
from clearance import asmesh,merge,wrap,hit,gap,obstacles,exportmesh
import fcl,json
from collections import Counter
def group():
 return [[(n,cq.Shape.importBrep('cache/g%d-%d.brep'%(j,i)),col) for i,(n,col) in enumerate(l)] for j,l in enumerate(json.load(open('cache/list.json')))]
def obj(l):return wrap(merge([asmesh(g) for n,g,c in l]))
def setat(o,r,t):o.setTransform(fcl.Transform(np.ascontiguousarray(r),np.array(t,dtype=float)))
def check(full):
 L=group()
 B=obj(L[0]);F=wrap(obstacles().apply_translation([-195,-155.8,362.45]))
 sys.path.insert(0,'../FullTilt')
 from stops import fixed
 F2=wrap(fixed)
 screws=wrap(merge([asmesh(tube(x,y,-130,206,4.15)) for x,y in NUT]))
 arms=[obj(g) for g in L[1:4]]
 arms2=[obj(g[:7]+g[17:]) for g in L[1:4]]
 J=[obj(L[4]) for i in range(3)]
 J2=[obj([('plate',stud().cut(tube(0,0,-10,8.15,18)),'')]+L[4][1:]) for i in range(3)]
 # All rotations are about the ball centre. Exclude the ball surface in the running clearance screen.
 I=np.eye(3); ct=Counter();gaps={}
 def probe(name,o,b):
  if hit(o,b):
   if ct[name]==0:
    res=fcl.CollisionResult();fcl.collide(o,b,fcl.CollisionRequest(num_max_contacts=1,enable_contact=True),res);print('fail',name,t,d,res.contacts[0].pos,flush=True)
   ct[name]+=1
  elif full and t==30 and d%15==0 and 'joint' not in name and 'frame' not in name:
   g=gap(o,b)
   if name not in gaps or gaps[name][0]>g:gaps[name]=(g,d)
 A,H=sweep(5 if full else 10,1 if full else 5)
 R,O,Z,S=solve(P,D,A,H)
 for j,(t,d,r,o,z,s) in enumerate(zip(A,H,R,O,Z,S)):
  o=o+[0,0,LEVEL];setat(B,r,o)
  probe('bed frame',B,F);probe('bed screws',B,screws)
  for k in range(3):
   center=np.r_[P[k],z[k]+LEVEL]; tr=[0,0,z[k]+LEVEL]
   r0=r@Rot.from_rotvec([0.,0.,atan2(D[k,1],D[k,0])]).as_matrix()
   setat(arms[k],I,tr);setat(arms2[k],I,tr)
   setat(J[k],r0,center);setat(J2[k],r0,center)
   probe('arm%d bed'%k,arms[k],B)
   probe('arm%d frame'%k,arms[k],F2);probe('arm%d external'%k,arms2[k],F)
   probe('joint%d frame'%k,J[k],F)
   probe('joint%d screws'%k,J[k],screws)
   probe('joint%d arm'%k,J2[k],arms[k])
   if not j:probe('arm%d screws'%k,arms2[k],screws)
  if j%360==0: print(j,t,d,ct,flush=True)
 print(len(A),ct,gaps)
if __name__=='__main__': check(len(sys.argv)>1)
