from pcb import *
from functools import lru_cache
from itertools import product
import json
tip=-8.60
seat=65+tip
X=(1,0,0);Y=(0,1,0);Z=(0,0,1)
def C(x,y,z,r,h,n=Z):return cq.Solid.makeCylinder(r,h,(x,y,z),n)
def CY(x,y,z,r,h):return C(x,y,z,r,h,Y)
def B(x1,x2,y1,y2,z1,z2,r=0,axis='Y'):
 a=cq.Workplane().box(x2-x1,y2-y1,z2-z1)
 if r:a=a.edges('|'+axis).fillet(r)
 return a.val().translate(((x1+x2)/2,(y1+y2)/2,(z1+z2)/2))
def cap(x,y,z,r,h,f,L,axis=Y,sh=1.245):
 v=cq.Vector(*axis);p=cq.Vector(x,y,z)
 a=cq.Solid.makeCylinder(r,h,p-v*h,v).fuse(cq.Solid.makeCylinder(sh,L,p,v))
 return a.cut(cq.Workplane(cq.Plane(origin=p-v*(h+.1),normal=v)).polygon(6,f*2/3**.5).extrude(h*.6).val())
def mount():
 g=q(4).cut(B(-33,33,-30,30,20,seat))
 ring=C(0,0,seat,11.79,4.2).cut(C(0,0,seat-1,2.25,7))
 for x,y in product([-5.65685425,5.65685425],repeat=2):
  ring=ring.cut(C(x,y,seat-.1,1.42,5)).cut(C(x,y,seat+3.6,2.75,2))
 g=g.fuse(ring).clean()
 return g
def bridge(s):
 x=s*16.135
 def pad(y0,y1,z0,z1,r=1.6):
  return B(x-3.8,x+3.8,y0,y1,z0,z1,r)
 # lower and upper standoffs and continuous side rail
 a=pad(14.595,21.349,9.32,24.2,2.25).fuse(pad(15.4,20.7,20,65.9))
 a=a.fuse(pad(15.4,25.1,60.7,66.2,1.05)).fuse(pad(22.4,29.149,60.7,74.85,1.7))
 for xc,z,yy in [(s*16.25-.026,13.1789,16.65),(s*16.2+.004,64.8089,24.55)]:
  a=a.cut(CY(xc,12,z,1.68,20)).cut(CY(xc,12,z,3.01,yy-12))
 for z in [19.445,71.057]:a=a.cut(CY(x,12,z,1.511,19))
 return a.clean()
def shelf():
 # Clearance bores, two screw seats and centre land for the ALPS amplifier
 a=B(-10.9,10.9,50.149,54.6,59.7,70.31,2.2)
 for x in [-6.496,6.504]:
  a=a.cut(CY(x,49,65.009,1.71,7)).cut(CY(x,50.85,65.009,3.,5))
 a=a.fuse(CY(0,54.5,65.75,2.76,3.7)).cut(CY(0,54.,65.75,1.515,4.4))
 return a.clean()
def electronics():
 return [(n,col,g.rotate((0,0,0),X,180).translate((-5,58.9,65.75)))for n,col,g in pcb(0,0)]
def extras():
 parts={}
 parts['HC4 saddle']=mount()
 parts['ALPS board bracket']=shelf()
 for i,(n,col,g) in enumerate(electronics()):parts['pcb'+str(i)]=g
 for i,(x,y) in enumerate(product([-5.65685425,5.65685425],repeat=2)):
  parts['HC4 M2.5 x 6 '+str(i)]=cap(x,y,seat+3.60,2.25,2.5,2,6,(0,0,-1),1.009)
 parts['PTFE liner']=C(0,0,seat+.1,2,79.88-seat-.1).cut(C(0,0,seat,1.02,26))
 for s in [-1,1]:
  t=' L' if s<0 else ' R'
  parts['Fixed rail'+t]=bridge(s)
  parts['Upper M3 x 10'+t]=cap(s*16.2+.004,24.55,64.8089,2.75,1.65,2,10)
  parts['Lower M3 x 10'+t]=cap(s*16.25-.026,16.65,13.1789,2.75,1.65,2,10)
  parts['Clamp M3 x 20'+t]=cap(s*6.5+.004,50.85,65.009,2.75,3.,2.5,20,(0,-1,0))
  parts['Seat sleeve'+t]=CY(s*6.5+.004,46.749,65.009,2.9,3.4).cut(CY(s*6.5+.004,46.7,65.009,1.7,4))
 return parts
chList=[k for k in chList if k not in [37,38]]
if __name__=='__main__':
 a=extras()
 for k,g in a.items():
  if len(g.Solids())!=1 or not g.isValid(): print('bad',k,len(g.Solids()),flush=True)
  g.exportBrep(k+'.brep')
 c,h=pickle.load(open('check.p','rb'))
 ref={k:v for k,v in (c|h|Hmes(tip)).items() if k not in [4,'c37','c38']}
 new={k:mesh(g)for k,g in a.items()}
 pickle.dump((ref,new),open('work.p','wb'))
 tight(cm(new),cm(ref),.25)
 z=cm(new)
 print('inside',flush=True)
 for i,j in combinations(z,2):
  if i.startswith('pcb') and j.startswith('pcb'):continue
  if gap(z[i],z[j])<.001:
   print(i,j,round(chk(a[i],a[j]),4),flush=True)
