from bounds import *
from pathlib import Path
from embreex.rtcore_scene import EmbreeScene
from embreex.mesh_construction import TriangleMesh
out=Path('../outputs/R2 250/Camera study')
root=Path('../.feed43/motion')
from scipy.interpolate import BSpline
from numpy.linalg import norm
s=(root/'run.py').read_text()
exec(s[s.index('n=24;'):s.index('lib=ct.')]+s[s.index('def seg('):s.index('def seed')])
s=(root/'check.py').read_text()
exec(s[s.index('stations=np.'):s.index('def setup')])
s=(root/'render.py').read_text()
exec(s[s.index('def bez('):s.index('def show(')])
D=load('.feed43/motion/corner/render')
a=np.load(root/'raster3.npz');XY=a['xy'];X=a['x']
def tri(v,f):
 sc=EmbreeScene();TriangleMesh(sc,np.require(v[:,:3],'f4','C'),np.require(f,'i4','C'));return sc
def mobile(xy):
 x=X[np.where(np.all(XY==xy,axis=1))[0][0]]
 cp=poles(x,xy);p=M@cp
 centers,rots=clipFrames(p,cp,x)
 verts=[];faces=[];off=0
 def add(v,f):
  nonlocal off
  verts.append(v);faces.append(f+off);off+=len(v)
 for j in range(6):
  v,f=D['saddle'if j<4 else 'snap']
  add(np.column_stack((centers[j]+v[:,:3]@rots[j].T,v[:,3:6]@rots[j].T,v[:,6:])),f)
 h,c,t=p
 for path,r,rgb in [(np.vstack([h,ha,hf[1:]]),9.5,[.9,.88,.85]),(np.vstack([c,cf,cb-[0,0,81]]),3,[.14,.16,.19]),(t,2,[0,.7,.68])]:
  path=fit(path,170);u=unit(np.gradient(path,axis=0));v=unit(np.cross(u,[.32,.42,1]));w=np.cross(u,v)
  z=np.arange(16)*np.pi/8;nn=(v[:,None,:]*np.cos(z)[None,:,None]+w[:,None,:]*np.sin(z)[None,:,None]).reshape(-1,3)
  i=np.arange(len(nn)-16);j=i+1-16*(i%16==15)
  add(np.column_stack((np.repeat(path,16,axis=0)+nn*r,nn,np.tile(rgb,(len(nn),1)))),np.vstack([np.stack([i,j,i+16],1),np.stack([j,j+16,i+16],1)]))
 return np.vstack(verts),np.vstack(faces)
def project(p,t,h):
 p=np.array(p);d=unit(np.array(t)-p);u=unit(np.cross(d,[0,0,1])) if norm(d[:2])>.001 else np.array([1,0,0])
 w=np.cross(u,d);return p,np.stack((u,w,d)),np.tan(np.deg2rad(h/2))*np.array([1,9/16])
ctr=[-195,155.8,-213.4]
cams={'Roof':([-195,155.8,110],ctr,82),'Front':([-195,-130,-104],[-195,155,-230],90),
 'FL':([-348,-42,-140],[-182,149,-219],90),'FR':([-42,-42,-140],[-208,149,-219],90),
 'Left':([-462,158,-189],ctr,90),'Right':([72,158,-189],ctr,90),
 'RL':([-345,330,80],[-183,135,-205],90),'RR':([-45,330,80],[-207,135,-205],90),
 'Rear':([-195,350,80],[-195,122,-210],90),'LL':([-426,65,-90],ctr,90),'LR':([-426,273,-86],ctr,90),
 'Low':([-195,-120,-190],ctr,90),'Rlow':([72,235,-184],ctr,90),'Llow':([-462,235,-184],ctr,90),
 'TopL':([-339,95,65],ctr,90),'TopR':([-51,95,65],ctr,90),
 'Face':([-195,-165,-140],[-195,155,-235],80),'FL2':([-352,-96,-121],[-185,136,-216],90),'FR2':([-38,-96,-121],[-205,136,-216],90),
 'Back':([-195,455,-100],ctr,90),'UL':([-480,155,-84],ctr,90),'UR':([90,155,-70],ctr,90)}
def cast(sc,p,d):
 return sc.run(np.require(p,'f4','C'),np.require(d,'f4','C'),output=1)
def batch():
 static={k:tri(*D[k]) for k in ['fixed','beam','head']}
 coords=np.array([xy for xy in [(x,y)for y in (25,75,125,175,225,250) for x in (0,50,125,200,250)]])
 g=np.mgrid[0:251:5,0:251:5].T.reshape(-1,2)
 Q=np.c_[g+[-320,30.8],np.full(len(g),-213.35)]
 C=[];base=[]
 for key,(pos,t,h) in cams.items():
  p,R,F=project(pos,t,h);view=(Q-p)@R.T
  base.append(np.all(abs(view[:,:2])<view[:,2:]*F,axis=1));C.append(np.broadcast_to(p,Q.shape))
 P=np.vstack(C);V=np.tile(Q,(len(C),1))-P
 def hit(sc,shift=0):
  r=cast(sc,P-shift,V)
  return (r['tfar']>.99999).reshape(len(C),-1)
 base=np.array(base)&hit(static['fixed'])
 res=[];bc={}
 for xy in coords:
  d=np.r_[xy-[125,122.451],0]
  if xy[1] not in bc:bc[xy[1]]=hit(static['beam'],[0,d[1],0])
  res.append(base&bc[xy[1]]&hit(static['head'],d)&hit(tri(*mobile(xy))))
  print(xy,np.round(np.mean(res[-1],axis=1)*100).astype(int),flush=True)
 np.savez('data',keys=list(cams),coords=coords,mask=res)
if __name__=='__main__':batch()
