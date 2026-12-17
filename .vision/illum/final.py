from base import *
from scipy.spatial.transform import Rotation
import sys
def redefine():
 for key,z,w in [('front',-64,26),('left',-77,30),('right',-77,24),('rearL',-92,18),('rearR',-92,18),('lowsL',-187,14),('lowsR',-187,14)]:
  c,a,l,n,m=bars[key];c[2]=z
  if key=='right':c[0]=7
  if key=='left':c[1]=147;c[0]=-430
  if key=='rearR':c[0]=-90;l=100
  if key=='rearL':c[0]=-310;l=100
  if key.startswith('rear'):c[1]=385
  if key.startswith('low'):c[1]=165;l=250
  n=unit(np.array(target)-c-a*(a@(target-c)))
  bars[key]=c,a,l,n,w
redefine()
# Wide upper field and paired low side grazing fills. Y beyond nominal print area at both ends.
for k in ('lowsL','lowsR','right'):
 c,a,l,n,w=bars[k];l=350 if k.startswith('low') else 300;c[1]=195 if k.startswith('low')else 180
 bars[k]=c,a,l,n,w
for k,x in [('tailL',-418),('tailR',28)]:
 c=np.array([x,344,-260]);a=Z;n=unit(target-c-a*(a@(target-c)))
 bars[k]=c,a,100,n,20
keys=['front','left','right','lowsL','lowsR','tailL','tailR']
def lampstrength(lamps,n,ps,v,nn,ng,cut=True):
 ds=np.linalg.norm(v,axis=1);u=v/ds[:,None]
 ws=np.maximum(0,-np.einsum('ij,ij->i',u,np.tile(nn,(len(lamps),1))))*np.maximum(0,np.einsum('ij,ij->i',u,np.repeat(n,ng,0)))*(250/ds)**2
 if cut:
  # ideal shade cuts upward and near-horizontal rays; cutoffs must be prototyped
  ws[(-u[:,2])<np.sin(np.radians(np.repeat([cutoff(k) for k in keys],NP*ng)))]=0
 return ws
def cutoff(key):return {'tailL':0,'tailR':0,'front':23,'left':23,'rearL':18,'rearR':18,'lowsL':4,'lowsR':4,'frontL':0,'frontR':0,'lowerF':11}.get(key,0)
def calc(k,sc):
 if sc==0:
  q=np.mgrid[0:251:10,0:251:10].T.reshape(-1,2);n=np.tile(Z,(len(q),1));q=np.c_[q+[-320,30.8],np.full(len(q),zfirst)]
 if sc==1:
  s=Path('faces.py').read_text();exec(s[s.index('def targets('):s.index('data=[targets')],globals())
  q,n,tag=targets((120,120,100,0,0),step=10)
 if sc==2:
  a=np.linspace(-5,5,11);q=np.array([[x,y,zfirst]for x in a for y in a if x*x+y*y>=1]);n=np.tile(Z,(len(q),1))
  q[:,:2]+=tip0[:2]
 if sc==3 or sc==4:
  q=np.mgrid[0:251:10,0:251:10].T.reshape(-1,2)-125
  r=Rotation.from_euler('x',(1 if sc==3 else -1)*12,degrees=True).as_matrix()
  q=np.c_[q,np.zeros(len(q))]@r.T+[-195,155.8,-238];n=np.tile(r[:,2],(len(q),1))
 if sc!=2:
  p,v1,_=reach(ls,q,n)
  weights=lampstrength(ls,ns,p,v1,n,len(q))
  weights*=staticclear(p,v1)
  co=np.array([p1 for p1,r,f in camlist]);cp,cv,cos=reach(co,q,n)
  mask=np.array([np.all(abs(((q-p1)@r.T)[:,:2])<((q-p1)@r.T)[:,2:]*f,1)for p1,r,f in camlist])
  mask &= (staticclear(cp,cv)&cos).reshape(4,-1)
 m=[];cdata=[];bc={}
 for ii,xy in enumerate(poses):
  d,by=headset(xy,k)
  mos=motion[k][ii]
  if sc==2:
   p,v1,_=reach(ls,q+d,n)
   weights=lampstrength(ls,ns,p,v1,n,len(q))*staticclear(p,v1)
  if sc==2 or xy[1] not in bc:
   bc[xy[1]]=visible(beam,p,v1,by)
  a=weights*bc[xy[1]]*visible(headsGeo[k],p,v1,d)*visible(mos,p,v1)
  total=a.reshape(len(keys),NP,-1).mean(1)
  if sc!=2:
   see=mask&(visible(headsGeo[k],cp,cv,d)&visible(beam,cp,cv,by)&visible(mos,cp,cv)).reshape(4,-1)
   cdata.append(see)
  if sc==2:
   qt=q+d
   inside=((qt[:,0]>=-320)&(qt[:,0]<=-70)&(qt[:,1]>=30.8)&(qt[:,1]<=280.8))
   cdata.append(inside)
  m.append(total)
 stats=np.array(m)
 w=stats.transpose(1,0,2).reshape(len(keys),-1)
 pcut=np.array(cdata).ravel()if sc==2 else np.ones(w.shape[1],bool)
 if sc==2:
  pp,vv,_=reach(leds,q,n)
  ring=visible(headsGeo[k],pp,vv).reshape(len(leds),-1).sum(0)
  print('ring',k, np.unique(ring,return_counts=True),flush=True)
 else:ring=[]
 np.savez_compressed('illum/h'+str(sc)+k,names=keys,stats=stats,mask=cdata,q=q,n=n,ring=ring)
 print(k,sc,'lit %', (100*(w[:,pcut]>0).mean(1)).round(1),'avg',w[:,pcut].mean(1).round(2),flush=True)
if __name__=='__main__':
 import time
 NP=18; ls,ns=qbars(keys,9,2)
 for k in ['cpap','4010']:
  if k=='cpap':
   motion={k:[tri(*mobile(xy))for xy in poses]}
  else:
   hh=read('phead-select')
   motion={k:[tri(*fuse([(v,f)for i,l,v,f,c in hh if i==1]))]*len(poses)}
  for sc in [2,0,1,3,4]:
   calc(k,sc)
