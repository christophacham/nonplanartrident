from imxpose import setup
from iopt import *
from scipy.spatial.transform import Rotation
import sys
ex='final' in sys.argv
if ex:kit(pickle.load(open('imx.pkl','rb')))
v0,f0=D['fixed'];bare=tri(v0,f0[keep[f0[:,0]]])
exec(Path('faces.py').read_text().split('rays=[project(*cam) for cam in cc]')[1].split('data=[targets')[0])
cams1=[cam(*c)for c in setup.values()]
def check(cams1):
 rays=[project(*c) for c in cams1]
 g=np.mgrid[-125:126:5,-125:126:5].T.reshape(-1,2)
 uv=np.c_[g,np.zeros(len(g))]
 scen={};vs=[];normals=[];faces=[]
 for lab,x,y,z in [('Level',0,0,-205.8),('Parked',0,0,-213.35),('Front up',-12,0,-238),('Rear up',12,0,-238),('Left up',0,12,-238),('Right up',0,-12,-238),('Lowered',0,0,-320)]:
  r=Rotation.from_euler('xy',[x,y],degrees=True).as_matrix()
  vs.append(uv@r.T+[-195,155.8,z]);normals.append(np.tile(r[:,2],(len(uv),1)));faces.append(np.full(len(uv),-1));scen[lab]=len(uv)
 for s in scenarios:
  pts,n,ff=targets(s,5)
  vs.append(pts);normals.append(n);faces.append(ff)
  scen['%dx%dx%d at %+d %+d'%s]=len(pts)
 Q=np.vstack(vs);N=np.vstack(normals);m=np.hstack(faces)
 P=[];V=[];base=[];angles=[]
 for p,R,F in rays:
  vec=Q-p;view=vec@R.T
  P.append(np.broadcast_to(p,Q.shape));V.append(vec)
  base.append(np.all(abs(view[:,:2])<view[:,2:]*F,axis=1)&(np.sum(-vec*N,axis=1)>0))
 P=np.vstack(P);V=np.vstack(V)
 def hit(sc,shift=0):return (cast(sc,P-shift,V)['tfar']>.99999).reshape(len(rays),-1)
 fixed=hit(ray.static['kit'])&hit(bare)&np.array(base)
 res=[];bc={};tips=[]
 o=np.array([p for p,r,l in rays])
 for xy in poses:
  d=np.r_[xy-[125,122.451],0];by=[0,d[1],0]
  if xy[1] not in bc:bc[xy[1]]=hit(static['beam'],by)
  s=tri(*mobile(xy))
  res.append(fixed&bc[xy[1]]&hit(static['head'],d)&hit(s))
  tip=np.array([-195.004,153.251,-205.70])+d
  valid=np.ones(len(o),bool)
  for sc,b in [(bare,0),(static['kit'],0),(static['beam'],by),(static['head'],d),(s,0)]:
   valid&=cast(sc,o-b,tip-o)['tfar']>.99999
  for i,(p,R,F) in enumerate(rays):
   v=R@(tip-p);valid[i]&=np.all(abs(v[:2])<v[2]*F)
  tips.append(valid)
 res=np.array(res);tips=np.array(tips)
 print('tip',tips.sum(0),tips.any(1).sum(),(tips.sum(1)>1).sum(),poses[tips.sum(1)<2])
 with open(out/'Nozzle.csv','w')as file:
  w=csv.writer(file);w.writerow(['X','Y','C','E','F','count'])
  for xy,t in zip(poses,tips):w.writerow([*xy,*t.astype(int),sum(t)])
 i=0
 with open(out/'Sightlines.csv','w')as file:
  w=csv.writer(file);w.writerow(['Scenario','Surface','Samples','C mean %','E mean %','F mean %','Combined mean %','Combined worst %','X worst','Y worst','Always missed points'])
  for lab,n in scen.items():
   sl=slice(i,i+n);i+=n
   for j,face in enumerate(['All','Top','Left','Right','Front','Rear'] if 'at 'in lab else ['All']):
    rs=res[:,:,sl];rs=rs[:,:,m[sl]==j-1] if j else rs
    a=rs.any(1).mean(1)
    row=[lab,face,rs.shape[-1],*np.round(rs.mean((0,2))*100,2),round(100*a.mean(),2),round(100*a.min(),2),*poses[a.argmin()],(~rs.any((0,1))).sum()]
    if not j or '120x' in lab:print(*row)
    w.writerow(row)
 np.savez_compressed('imxsweep',poses=poses,tips=tips,mask=res)
check(cams1)
