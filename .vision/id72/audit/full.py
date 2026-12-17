from check import *
import csv,base64,zlib
# Use 250mm square local sheet samples. Extra tilt cases lower the bed so the high corners are below the nozzle.
C=[0,1,2,3,4,5,6,7,8]
A=[(0,0,72.75),(0,0,0),(0,0,-100),(10,5,0),(20,5,0),(20,90,0),(20,180,0),(20,270,0),(30,5,-25),(30,135,-25),(30,225,-25),(30,315,-25)]
# XY in printer workspace. The omitted near-left corner has the cutter.
xylist=[(x,y)for y in [20,65,125,185,245] for x in [25,75,125,175,225]]
def depths(sc,p,d,sh):
 return cast(sc,p-sh,d)['tfar']
def closest(l):
 m=l[0].copy();ix=np.zeros(len(m),np.uint8)
 for j,r in enumerate(l[1:],1):
  better=r<m;ix[better]=j;m[better]=r[better]
 return m,ix
def run():
 n=121
 q=np.stack([points(a,n) for a in A]+[O+[0,0,72.75]+(points(A[0],n)-O-[0,0,72.75])*.4]);A.append((0,0,-27.25))
 Q=np.broadcast_to(q,(len(C),*q.shape))
 P=np.broadcast_to(campos[C,None,None,:],Q.shape).reshape(-1,3).copy()
 d=Q.reshape(-1,3)-P
 proj=np.einsum('cijn,cmn->cijm',d.reshape(Q.shape),Rays[C])
 inside=(abs(proj[:,:,:,:2])<proj[:,:,:,2:3]*F).all(-1).ravel()
 vs=~hits(fixed,P,d)
 lmp=~hits(lamps,P,d);br=~hits(harness,P,d)
 def avg(v):return v.reshape(len(C),len(A),-1).mean(-1)
 data=[];heat=[];dualmap=[];detail=[];near=[]
 # Thermal sensor pixel centres, rectilinear 160:120, inverse map to bed.
 xx,yy=np.meshgrid((np.arange(160)+.5)/80-1,1-(np.arange(120)+.5)/60)
 e=np.column_stack([xx.ravel()*F[0],yy.ravel()*F[1],np.ones(xx.size)])
 ve=(e[None,:,:]@Rays[C]).reshape(-1,3).copy()
 pp=np.broadcast_to(campos[C,None,:],(len(C),len(e),3)).reshape(-1,3).copy()
 fs=depths(fixed,pp,ve,0)
 lf=depths(lamps,pp,ve,0);bf=depths(harness,pp,ve,0)
 front=[(x,y)for x,y in xylist]
 for j,(x,y) in enumerate(front):
  print(j,x,y,flush=True)
  sh=np.array([x-125,y-122.451,0]);sy=sh*[0,1,0]
  if j%5==0:
   beamstrip=~hits(beam,P,d,sy)
   dbeam=depths(beam,pp,ve,sy)
  hose=tri(*mobile(np.array([x,y])))
  still=inside&vs; gantry=still&beamstrip;withhead=gantry&~hits(air,P,d,sh);vm=withhead&~hits(hose,P,d)
  cdepth,lab=closest([fs,dbeam,depths(air,pp,ve,sh),depths(hose,pp,ve,0)])
  heat.append((cdepth,lab))
  if j==12:
   dualcov=avg(gantry&lmp&br&~hits(dual,P,d,sh))
   dualmap=closest([np.minimum(fs,lf),dbeam,depths(dual,pp,ve,sh),bf])
  data.append(np.stack([avg(inside),avg(still),avg(gantry),avg(withhead),avg(vm)]))
  nose=np.array([-320+x,30.8+y,-205.65])
  # infinitesimal point at contact and points displaced radially in horizontal plane at layer height
  sector=np.arange(72)*2*np.pi/72
  pointsN=nose+np.array([0.,2.,5.,10.,20.,35.,50.,70.])[:,None,None]*np.c_[np.cos(sector),np.sin(sector),np.zeros(72)]
  live=(abs(pointsN[...,:2]-O[:2])<=125.001).all(-1)
  T=np.broadcast_to(campos[C,None,None,:],(len(C),*pointsN.shape))
  V=(pointsN-T).reshape(-1,3);T=T.reshape(-1,3)
  visible=~(hits(beam,T,V,sy)|hits(air,T,V,sh)|hits(hose,T,V)|hits(fixed,T,V))
  near.append((visible.reshape(len(C),8,-1)&live).sum(-1)/live.sum(-1))
  del hose
 data=np.array(data);near=np.array(near)
 np.savez_compressed('full',data=data,near=near,dual=dualcov,xy=xylist,angles=A,cam=campos[C],names=np.array(camnames)[C],camrot=Rays[C],F=F)
 def pack(depth,label):return (np.clip(depth,0,4095)*10).round().astype(np.uint16).reshape(len(C),120,160),label.reshape(len(C),120,160)
 ds,ls=zip(*[pack(*q)for q in heat+[dualmap]])
 np.savez_compressed('fullDepth',depth=ds,label=ls)
 for i in range(len(C)):
  z=data[:,4,i,:]
  print(camnames[i],'first,level,t20,t30',np.round(100*np.stack([data[0,0,i],z.mean(0),z[12],z.max(0),dualcov[i]])[:,[0,1,4,8]],1).tolist(),'best',front[z[:,0].argmax()],'near',near[:,i].mean(0).round(2))
if __name__=='__main__':run()
