from sceneP import *
from functools import lru_cache
from scipy.interpolate import BSpline
import time,sys,os,io,subprocess
tmp=here/'playback'
# Rigid groups from the local Trident. The cutaway uses separate faces from the matching solid files.
with open(S.work/'scene.pkl','rb') as fh:
 allgroups=pickle.load(fh)
for k,m in allgroups.items():
 if k[0] in ['Slide','Gantry']:ref[k]=m
del allgroups
ph=np.loadtxt(here/'press.csv',delimiter=',',skiprows=3,usecols=(3,2))
def state(x,y):
 return min(11.,x),x,y,float(np.interp(y,ph[:,1],ph[:,0]))
def transform(n,h,x,y,i):
 off=delta+[x,y,0]
 if n in ['Post','Idler']:return T(-offset)
 if n=='Gantry':return T([0,off[1]-S.origin[1],0])@T(-offset)
 if n=='Slide':return T(off-S.origin)
 if n in ['Head','Caddy','Lever']:return T(off)@(S.rot(i) if n=='Lever' else T([0,10*sin(radians(i))+1.744*(1-cos(radians(i))),0]) if n=='Caddy' else np.eye(4))
 if n.startswith('b/'):return T(slide(h))
 if n.startswith('c/'):return T([x,y,0])
 return np.eye(4)
hoses={}
for name in ['motion496','bundled']:
 q=np.load(name+'.npz')['ctrl'].reshape(11,11,-1,3)
 l=q.shape[2];bs=BSpline(np.r_[np.zeros(3),np.arange(l-2),np.full(3,l-3)],np.eye(l),3)(np.linspace(0,(l-3)*.61,530))
 hoses[name]=np.einsum('jk,mnkl->mnjl',bs,q[:5,:2])
def cables(x,y):
 u=(x+.5)/25;v=(y+.15)/25
 def path(n):
  m=hoses[n]
  j=int(u);f=u-j
  p=m[j]*(1-f)+m[j+1]*f
  return p[0]*(1-v)+p[1]*v-offset
 h=path('motion496');b=path('bundled')
 ll=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(h,axis=0),axis=1))]
 def sample(j):return np.stack([np.interp(j,ll,h[:,k])for k in range(3)],axis=-1)
 ls=np.linspace(0,191,494)
 a=sample(ls)
 out={('hose','D5D7D3'):render.wire(a,8.88+.635*np.cos(ls*2*pi/4.35),32),('lead','212B34'):render.wire(b[:405],3.,16)}
 for j,q in enumerate([74.44,166.44]):
  p=sample(q)
  k=max(6,min(len(b)-7,np.argmin(np.linalg.norm(b-p,axis=1))))
  out['clip'+str(j),'BF1F2F']=tm.util.concatenate([render.wire(sample(np.linspace(q-3.3,q+3.3,9)),11.12,28),render.wire(b[k-5:k+6],5,16),render.wire(np.linspace(p,b[k],4),3.3)])
 return out
def geometry(st,zone):
 h,x,y,i=st
 g={}
 for (n,c),m in ref.items():
  if zone=='main' and n.startswith('c/'):continue
  if zone=='detail' and n in ['Head','Caddy','Idler','Post','Gantry','Slide']:continue
  if zone=='side' and (n in ['Idler','Post','Gantry','Slide'] or n.startswith('c/')):continue
  g[n,c]=m.copy().apply_transform(transform(n,h,x,y,i))
 g['spring','AEBCCD']=wire(addSpring(h))
 if zone=='main':g.update(cables(x,y))
 return g
maincams=[[.44,-1,.26],[.17,-1,.33],[.66,-1,.24],[-.22,-1,.36]]
detcams=[[1,.45,.07],[1,.1,.48],[.15,-1,.18],[.9,.57,-.17]]
def preview():
 print('start',len(ph),ph[0],ph[-1],flush=True)
 for mode in ['main','detail']:
  W,H=(360,333) if mode=='main' else (340,265)
  grid=Image.new('RGB',(4*W,2*H),'white')
  for row,xy in enumerate([(47,0),(0,ph[-1,1])]):
   st=state(*xy)
   g=geometry(st,mode)
   if mode=='main' and row==1:
    for (n,c),m in g.items():
     if n not in ['Head'] and not '/' in n:print(n,c,len(m.faces),m.bounds.ravel().round(1))
   for j,eye in enumerate(maincams if mode=='main' else detcams):
    a=draw(g,eye,[63,41,91] if mode=='main' else [27,26,103],222 if mode=='main' else 72,(W,H),1)
    grid.paste(a,(W*j,H*row))
  grid.save(tmp/(mode+'.png'));print(mode,flush=True)
if __name__=='__main__':preview()
