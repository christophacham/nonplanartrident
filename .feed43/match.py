from flex import *
from pathlib import Path
import multiprocessing as mp,time,sys
def frame(k,stations):
 if k==-1:
  a=np.deg2rad(44);u=np.array([-np.cos(a),np.sin(a),0])
  p1=O+[0,18.,166]+46*u+70*np.array([-np.sin(a),1-np.cos(a),0])
  r=(363.4-p1[1])/2
  theta=(stations-(70*a+p1[0]+279))/r
  center=np.stack([-279-r*np.sin(theta),363.4-r-r*np.cos(theta),theta*0+O[2]+166],1)
  vel=np.stack([-np.cos(theta),np.sin(theta),theta*0],1)
 else:
  h=H[k+1];center=sample(h,stations);vel=sample(h,stations+1)-sample(h,stations-1);vel/=norm(vel,axis=1)[:,None]
 return center,vel
def get(k):return xylist[k+1],H[k+1],CC[k+1]
flexdata=np.load('poses.npz');H=flexdata['h'];CC=flexdata['c'];PP=flexdata['p']
xylist=np.vstack([np.zeros(2),np.load(C/'motion496.npz')['xy']])
def base(k):
 from review import choose
 return choose(k)[2]
src=open('flex.py').read().split("if __name__")[0]
src=src.replace('L=430,R=30,mode=0','L=465,R=28.5,mode=0,stations=np.array([120.44,212.44]),OC=14.8').replace('xy,h,c=state(k)','xy,h,c=get(k)').replace('t[1:-1].reshape','t[1:-1].reshape')
src=src.replace('  p=M@curve(t);','''  us=t[-len(stations):]/20;t=t[:-len(stations)]
  p=M@curve(t);''')
src=src.replace('  gg=M.T@gp', '''  gg=M.T@gp
  # guide station and tangent, with a free rotation about the hose
  poles=curve(t)
  m=sb(us);dm=dsb(us);ddm=ddsb(us)
  cp=m@poles;vel=dm@poles;aa=ddm@poles
  diff=cp-ring;ax=np.sum(diff*tang,1)
  dr=np.sqrt((diff*diff).sum(1)+1e-8)
  er=dr-OC
  spd=np.sqrt((vel*vel).sum(1)+1e-8);di=vel/spd[:,None]
  tilt=di-tang
  mult=[3.,88.,3050.][j]
  velw=8 if k!=-1 else 18.
  e+=mult*(ax@ax+er@er+velw**2*(tilt*tilt).sum())
  dp=2*mult*(tang*ax[:,None]+diff*(er/dr)[:,None])
  dv=2*mult*velw**2*(tilt-di*np.sum(di*tilt,1)[:,None])/spd[:,None]
  # PTFE clip exterior roundover, clearance from cable and cover
  dclip,ic=cc.query(cp);ex=np.minimum(dclip-9.0,0)
  e+=w2*ex@ex;dp+=2*w2*(cp-c[ic])*(ex/dclip)[:,None]
  outz=np.maximum(cp[:,2]+25.7,0)
  e+=w2*outz@outz;dp[:,2]+=2*w2*outz
  for dim,sign,where in [(0,1,-380),(1,-1,380)]:
   d0=np.maximum((cp[:,dim]-where)*sign,0)
   dz=np.maximum(-cp[:,2]-40,0)
   rr0=np.sqrt(d0*d0+dz*dz+1.e-8);er0=np.minimum(0,rr0-8.0)
   e+=w2*er0@er0;dp[:,dim]+=2*w2*er0/rr0*d0*sign;dp[:,2]-=2*w2*er0/rr0*dz
  v0=cp-np.minimum([-380,400,0],np.maximum([-400,380,-300],cp))
  d0=np.sqrt((v0*v0).sum(1)+1e-8)
  e0=np.minimum(0,d0-8.0);e+=w2*e0@e0;dp+=2*w2*v0*(e0/d0)[:,None]
  gg+=m.T@dp+dm.T@dv
  gt=(dp*vel+dv*aa).sum(1)
''').replace('gg[-2]@V]','gg[-2]@V,gt/20]')
src=src.replace(' for j,steps in enumerate([210,245,265]):',''' ring,tang=frame(k,stations)
 q=base(k)
 if mode>=5: q=np.load('clips/'+str(k)+'_'+str({5:4,6:5,7:1,8:0,9:6}.get(mode,4))+'.npz')['q']
 if mode==2: q=np.load('t/%s_465_0.npz'%k)['q']
 if mode==3: q=trial0(k,465,30,2)[0]
 rr=norm((W@q)[:,None,:]-ring,axis=2)
 seed=(stations+np.interp(stations,[60,150,210],[77.,75.,62.]))/L*(n-3)
 us=np.clip((np.argmin(rr+.9*abs(np.linspace(0,n-3,len(W))[:,None]-seed),axis=0)/(len(W)-1))*(n-3),seed-1.65,seed+1.65)
 x0=np.r_[q[1,2]-q[0,2],q[2:-2].ravel(),(q[-2]-q[-1])@V,us*20]
 sb=BSpline(np.r_[np.zeros(3),np.arange(n-2),np.full(3,n-3)],np.eye(n),3)
 dsb=sb.derivative();ddsb=dsb.derivative()
 for j,steps in enumerate([145,260,520]):''').replace("len(x0)-2)+[(4.5,9)]","len(x0)-2-len(stations))+[(4.5,9)]+[(20*i-66,20*i+66) for i in seed]").replace(' q=curve(x0);p=W@q;ds=seg(p)',''' us=x0[-len(stations):]/20;q=curve(x0[:-len(stations)]);p=W@q;ds=seg(p)
 cp=sb(us)@q;vel=dsb(us)@q;di=vel/norm(vel,axis=1)[:,None]
 er=norm(cp-ring,axis=1)-OC
 ax=np.sum((cp-ring)*tang,axis=1)
 tilt=np.rad2deg(np.arccos(np.clip(np.sum(di*tang,axis=1),-1,1)))
''').replace('(hc,14.7)','(hc,14.15)').replace('2.2*cushion','1.25*cushion').replace(' return q,np.array(st)',' return dict(q=q,s=np.array(st),us=us,cp=cp,di=di,tilt=tilt,er=er,ax=ax,ring=ring,tang=tang,stations=stations,OC=OC)')
src=src.replace('  # Crossbow','''  v0=p-np.minimum(base0+[32,62,157],np.maximum(base0+[-32,10,87],p));d0=np.sqrt((v0*v0).sum(1)+1e-8)
  delta=np.minimum(d0-5,0);delta[:17]=0
  e+=w2*delta@delta;gp+=2*w2*v0*(delta/d0)[:,None]
  for dim,sign,where in [(0,1,-380),(1,-1,380)]:
   d0=np.maximum((p[:,dim]-where)*sign,0)
   dz=np.maximum(-p[:,2]-40,0)
   rr0=np.sqrt(d0*d0+dz*dz+1.e-8);er0=np.minimum(0,rr0-5.7)
   if dim==1:er0[-7:]=0.
   e+=w2*er0@er0;gp[:,dim]+=2*w2*er0/rr0*d0*sign;gp[:,2]-=2*w2*er0/rr0*dz
  # Crossbow''').replace('base=O','base0=O').replace('hood=base+','hood=base0+').replace('[hood,base+','[hood,base0+')
dct={'get':get,'base':base,'frame':frame,'trial0':trial}
exec(src,dct)
def one(arg):
 k,m=arg
 v=dct['trial'](k,mode=m);np.savez('clips/%s_%s.npz'%(k,m),**v)
 return k,*[np.round(v[i],2).tolist() for i in ['s','er','tilt']]
if __name__=='__main__':
 j=int(sys.argv[1])
 with mp.Pool(3)as pl:
  for a in pl.imap(one,[(k,j) for k in (range(-1,121) if j==5 else np.load('clips/bad.npy'))]):print(*a,flush=True)
