from article import *
from hardware import basis
def anchor(k,side,z,width=2.50,th=.82,h=8.25):
 # Curved path inside the slotted frame anchor, open from either end along Y.
 cx=-370.3 if side<0 else -19.7
 cy=390.1
 def d(r):
  a=cq.Workplane('XY').moveTo(0,r).threePointArc((-r,0),(0,-r)).lineTo(1.,-r).radiusArc((4.,3.-r),-3.).lineTo(4.,r-3).radiusArc((1,r),-3.).close().extrude(width).val()
  return a
 def body(r,x,dz):
  a=cq.Workplane('XY').moveTo(0,r).threePointArc((-r,0),(0,-r)).lineTo(.16,-r).lineTo(x,1.-r).lineTo(x,r-1.).lineTo(.16,r).close().extrude(width+2*dz).val().translate((0,0,-dz))
  return a
 b=body(h+th/2,3.85+th/2,0).cut(body(h-th/2,3.85-th/2,.1))
 head=cq.Workplane('XY').box(2.9,4.6,4.1).edges('|Z').fillet(.5).translate((5.55,0,width/2)).val()
 b=b.fuse(head).clean()
 assert b.isValid() and len(b.Solids())==1
 if side>0:b=b.mirror('YZ')
 b=b.translate((cx,cy,z-width/2))
 a=np.linspace(pi/2,pi*1.5,41);v=np.vstack([np.c_[np.cos(a)*h,np.sin(a)*h],[[.2,-h],[3.8,1-h],[3.8,h-1],[.2,h],[0,h]]])
 pts=np.c_[cx-side*v[:,0],cy+v[:,1],z+np.zeros(len(v))]
 return (k+' Frame channel',b,'#89939E','Frame ties'),dict(id=k,group='Frame ties',label='Through the rear post anchor',color='#89939E',diameter=1.3,points=pts.tolist(),length=round(np.linalg.norm(np.diff(pts,axis=0),axis=1).sum(),2))
def anchors():
 return [anchor('R'+str(2*j+(1 if i==-1 else 2)),i,z)for i in [-1,1] for j,z in enumerate([-226.973,-346.973,-466.973])]
if __name__=='__main__':
 import pickle
 from trimesh.collision import CollisionManager
 init(sys.argv[1])
 from PIL import Image
 def tri(o):
  v,f=o.tessellate(.014,.12);return tr.Trimesh(np.array([q.toTuple()for q in v]),f)
 data=pickle.load(open('../.working-wire-motion/actual.pkl','rb'))
 stock={k:tr.Trimesh(v,f,process=False)for k,(v,f) in data.items()}
 for k in ['M01','M02','M03','M04','M06','M07','M08']:
  stock[k]=tri(shape(R[k]))
 for (k,b,c,g),info in anchors():stock[k]=tri(b)
 for n in ['M01','M02','M03','M04','M06','M07','M08']+[t[0][0] for t in anchors()]:
  a=stock[n];cm=CollisionManager();cm.add_object('wire',a)
  res=[]
  for k,m in stock.items():
   if k==n or any(m.bounds[0]>a.bounds[1]+1) or any(m.bounds[1]<a.bounds[0]-1):continue
   u=m
   if len(m.faces)>600:
    mask=((m.triangles.min(1)<=a.bounds[1]+1).all(axis=1))&((m.triangles.max(1)>=a.bounds[0]-1).all(axis=1))
    if not mask.any():continue
    t=m.triangles[mask].reshape(-1,3)
    u=tr.Trimesh(t,np.arange(len(t)).reshape(-1,3),process=False)
   gap=cm.min_distance_single(u)
   if gap<.36:res.append((k[:14],round(gap,3)))
  print(n,sorted(res),flush=True)
