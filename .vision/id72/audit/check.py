from kin import *
import os,pickle,sys,math,time,json
from pathlib import Path
home=Path.cwd();os.chdir('../..');sys.path.insert(0,str(Path.cwd()))
from study import mobile,tri,cast
from study import D as cad
os.chdir(home)
def load(s):return pickle.load(open(s+'.pkl','rb'))
def scene(k):return tri(*load(k))
v1,f1=cad['beam'];v2,f2=load('beamBelt');fixed=scene('stillFrame');beam=tri(np.vstack([v1[:,:3],v2]),np.vstack([f1,f2+len(v1)]));air=scene('air');dual=scene('dual');harness=scene('harness');lamps=scene('lights')
camnames=['Original','Lower 60','Lower 110','At rail','Front','Left','Right','Rear','Front low']
campos=np.array([[-195,155.8,185],[-195,155.8,125],[-195,155.8,75],[-195,155.8,-20],[-195,35,185],[-315,155.8,185],[-75,155.8,185],[-195,275.8,185],[-195,55,125.]])
def unit(x):return x/np.linalg.norm(x)
def project(p):
 d=unit(np.r_[-195,155.8,-205.65]-p)
 a=unit(np.cross(d,[0,1,0]));b=np.cross(a,d)
 return np.stack([a,b,d])
Rays=np.array([project(c) for c in campos])
F=np.tan(np.deg2rad(28.5))*np.array([1.,.75])
angles=[(0,0,72.75),(0,0,0),(0,0,-100),(10,5,0),(20,5,0),(20,90,0),(20,180,0),(20,270,0),(30,5,0),(30,135,0),(30,225,0),(30,315,0)]
def points(A,n):
 c,R,dz=pose(*A)
 g=((np.arange(n)+.5)/n-.5)*250
 a,b=np.meshgrid(g,g[::-1])
 return c+np.c_[a.ravel(),b.ravel(),a.ravel()*0]@R.T
def grid(n):return np.array([points(a,n) for a in angles])
def hits(tree,p,v,sh=0):
 return cast(tree,p-sh,v)['tfar']<.999998
def sweep():
 # Area sampled uniformly in the tilted surface's own coordinates. No print present.
 N=37
 pts=grid(N)
 print('Zmax',pts[:,:,2].max(axis=1))
 Q=np.broadcast_to(pts,(len(camnames),*pts.shape))
 P=np.broadcast_to(campos[:,None,None,:],Q.shape)
 diff=Q-P
 proj=np.einsum('cijn,cmn->cijm',diff,Rays)
 frame=np.all(np.abs(proj[:,:,:,:2])<=F*proj[:,:,:,2:3],axis=-1)
 P=P.reshape(-1,3).copy();D=diff.reshape(-1,3).copy()
 good=frame.ravel()&~hits(fixed,P,D)
 lights=hits(lamps,P,D);braid=hits(harness,P,D)
 coords=[(x,y) for y in [20,65,125,185,245] for x in [25,75,125,175,225]]
 def ratios(i):return np.mean(i.reshape(frame.shape),axis=2)*100
 def coverage(scene,p,d,mask,shift):
  r=np.zeros(len(mask),bool)
  r[mask]=~hits(scene,p[mask],d[mask],shift);return r
 poses=[];dualfix=[]
 for j,(x,y) in enumerate(coords):
  sh=np.array([x-125,y-122.451,0])
  ab=coverage(beam,P,D,good,[0,sh[1],0])
  ah=coverage(air,P,D,ab,sh)
  stuff=tri(*mobile(np.array([x,y])))
  ah=coverage(stuff,P,D,ah,0)
  du=coverage(dual,P,D,ab&~lights,sh)
  if x==y==125:dualfix=ratios(du&~braid)
  poses.append(np.stack([ratios(ab),ratios(ah),ratios(du)]))
  print(j,x,y,ratios(ah)[0,[0,1,4,8]].round(1),flush=True)
 np.savez('views.npz',m=np.array(poses),static=ratios(good),xy=coords,inframe=100*frame.mean(2),dual=dualfix,angs=angles,campos=campos)
def report():
 f=np.load('views.npz')
 for j in [0,1,4,8,11]:
  print('POSE',angles[j])
  print('cam | field | with still | beam mean | CPAP mean min max | CPAP centre | dual parked | best xy')
  for i,name in enumerate(camnames):
   b,c,d=f['m'][:,:,i,j].T
   print(name,np.round([f['inframe'][i,j],f['static'][i,j],b.mean(),c.mean(),c.min(),c.max(),c[12],f['dual'][i,j]],1),f['xy'][c.argmax()])
if __name__=='__main__':
 sweep();report()
