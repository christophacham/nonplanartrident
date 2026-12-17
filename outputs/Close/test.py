from simple import *
from clearance import asmesh,merge,wrap,hit,gap,obstacles
from collections import Counter
import fcl,sys
sys.path.append('../FullTilt')
from stops import fixed
from functools import lru_cache
LEVEL=40.
@lru_cache(None)
def base():
 if Path("cache/base15.brep").exists():parts=[cq.Shape.importBrep(f"cache/base{i}.brep") for i in range(16)]
 else:
  parts=cq.importers.importStep('../Study/01 Bed motion.step').val().Solids()[:16]
  for i,p in enumerate(parts):p.exportBrep(f"cache/base{i}.brep")
 return [(["Spring sheet",'Bed screw','Magnetic sheet','Ground screw','Thermal fuse','MIC6 bed','Bed screw','Fuse screw','Bed screw','Heater'][i] if i<10 else LABELS[(i-10)//2]+(' ball' if i%2==0 else ' post'),g,('ball' if i%2==0 else 'post') if i>9 else ('hot' if i in (4,9) else 'plate' if i in (0,5) else 'fix')) for i,g in enumerate(parts)]
def arm(k):
 g=one(cq.importers.importStep(f'Parts/A{k}.step').val())
 return [(n,place(b,k),c) for n,b,c in allbits(k,g)]
def group():return [base()]+[arm(k) for k in range(3)]
def obj(l):return wrap(merge([asmesh(g) for n,g,c in l]))
def setat(o,r,t):o.setTransform(fcl.Transform(np.ascontiguousarray(r),np.array(t,dtype=float)))
def poses(a,d):
 r,t,b=pose(a,d)
 o=t+r@[0,85,0]-np.array([195,155.8,-261.285])
 p=b-bflat
 return r,o,p[:,2],(p[:,:2]*DIR).sum(axis=1)
def check(full):
 L=group();B=obj(L[0]);F=wrap(obstacles().apply_translation([-195,-155.8,362.45]));F2=wrap(fixed)
 screws=wrap(merge([asmesh(tube(x,y,-130,206,4.1)) for x,y in NUT]))
 arms=[obj(g) for g in L[1:4]]
 arms2=[obj(g[:21]) for g in L[1:4]]
 skiprod=[obj([g[0]]+g[3:]) for g in L[1:4]]
 balls=obj(L[0][10::2]);posts=obj(L[0][11::2]);plate=obj(L[0][:10])
 I=np.eye(3);ct=Counter();gaps={};count=0
 def probe(name,o,b):
  if hit(o,b):
   if ct[name]==0:
    res=fcl.CollisionResult();fcl.collide(o,b,fcl.CollisionRequest(num_max_contacts=1,enable_contact=True),res);print('fail',name,t,d,res.contacts[0].pos,flush=True)
   ct[name]+=1
  elif t in [0,30] and 'external' not in name and 'frame' not in name and 'screw' not in name:
   g=gap(o,b)
   if name not in gaps or gaps[name][0]>g:gaps[name]=(g,d)
 for t in range(0,31,1 if full else 5):
  for d in range(0,360 if t else 1,5 if full else 10):
   r,o,z,s=poses(t,d);o=o+[0,0,LEVEL]
   for j in [B,balls,posts,plate]:setat(j,r,o)
   probe('bed frame',B,F);probe('bed screws',B,screws)
   for k in range(3):
    tr=[0,0,z[k]+LEVEL]
    for g in (arms,arms2,skiprod):setat(g[k],I,tr)
    probe('arm%d plate'%k,arms[k],plate);probe('arm%d ball'%k,skiprod[k],balls);probe('arm%d post'%k,arms[k],posts)
    probe('arm%d frame'%k,arms[k],F2);probe('arm%d external'%k,arms2[k],F)
    if not count:probe('arm%d screws'%k,arms2[k],screws)
   count+=1
  if t%5==0:print(t,d,ct,flush=True)
 print(count,ct,gaps)
if __name__=='__main__':check(len(sys.argv)>1)
