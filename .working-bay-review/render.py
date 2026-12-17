from pathlib import Path
import numpy as np, pickle, math,trimesh as tr
from numba import njit
from PIL import Image
from scipy.ndimage import gaussian_filter,maximum_filter,minimum_filter
@njit(cache=True)
def draw(v,f,c,d,img):
 for a,b,q in f:
  X,Y,Z=v[a];u,w,k=v[b]-v[a];s,t,l=v[q]-v[a]
  det=u*t-w*s
  if abs(det)<1e-7:continue
  nx=w*l-k*t;ny=s*k-u*l
  L=math.sqrt(det*det+nx*nx+ny*ny);sgn=1 if det>0 else -1
  light=(det*.76-nx*.33-ny*.58)*sgn/L
  shade=.54+.57*max(0,light);spec=25*max(0,(det*.92-nx*.19-ny*.34)*sgn/L)**9
  for y in range(max(0,math.ceil(Y+min(0.,w,t))),min(len(d),1+math.floor(Y+max(0.,w,t)))):
   for x in range(max(0,math.ceil(X+min(0.,u,s))),min(d.shape[1],1+math.floor(X+max(0.,u,s)))):
    m=((x-X)*t-(y-Y)*s)/det;n=((y-Y)*u-(x-X)*w)/det
    if m>=-1e-6 and n>=-1e-6 and n+m<=1.000001:
     z=Z+m*k+n*l
     if z<=d[y,x]:continue
     d[y,x]=z
     for i in range(3):img[y,x,i]=c[i]*shade+spec
draws,paths=pickle.load(open('draw.pkl','rb'))
def tube(p,r):
 p=np.asarray(p);p=p[np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>.0001]]
 vv=[]
 n=14
 for i,v in enumerate(np.gradient(p,axis=0)):
  v=v/np.linalg.norm(v)
  if not i:u=np.eye(3)[np.argmin(abs(v))]
  u=u-(u@v)*v
  if np.linalg.norm(u)<.001:u=np.cross(v,[1,0,0])
  u/=np.linalg.norm(u)
  t=np.linspace(0,2*np.pi,n,endpoint=False)
  vv.append(p[i]+(u*np.cos(t)[:,None]+np.cross(v,u)*np.sin(t)[:,None])*r)
 a=np.arange((len(p)-1)*n);b=np.where((a+1)%n==0,a+1-n,a+1)
 return np.vstack(vv),np.vstack((np.c_[a,a+n,b],np.c_[b,a+n,b+n])).astype(np.int32)
for k,c,r,p in paths:
 v,f=tube(p,r/2)
 draws.append([k,'wire',c[1:],v,f])
def view(key,w,h,ctr,span,slope=(0,0),kind=0):
 fac=2
 sc=w*fac/span
 eye=np.array([*slope,-1.]);eye/=np.linalg.norm(eye)
 right=np.cross(eye,[0.,1.,0.]);right/=np.linalg.norm(right);down=np.cross(right,eye)
 mat=np.stack([right,down,eye]).T
 W=w*fac;H=h*fac;d=np.full((H,W),-15000,np.float32);rgb=np.zeros((H,W,3),np.float32)
 for name,grp,col,v,f in draws:
  if grp=='dc' and kind not in (3,4,6,9):continue
  if kind==1 and grp not in ['corner','deck','frame','psu','motors','fans','rails']:continue
  if kind==2 and grp not in ['corner','deck','frame','rails','skirt','motors']:continue
  if kind==4 and grp not in ['dc','deck','ties','wire','frame']:continue
  if kind in (0,2,3,6,7)and grp in ('wire','mock','ties','shell'):continue
  if kind==4 and grp=='wire' and name not in ['FL1','FL2','FL3','FL4','P01','P02','P03','P04']:continue
  if kind==4 and name in ['1175','Frame']: continue
  if kind==5 and grp not in ('corner','deck','frame','wire','psu','motors'):continue
  if kind==5 and grp=='wire' and name not in ['LP','LN']:continue
  if kind==6 and grp in ('display','skirt','iec'):continue
  if kind==7 and grp not in ('corner',):continue
  if kind==9 and grp!='dc':continue
  if grp=='wire' and name=='LN':col='77cbf3'
  if kind==2 and grp=='deck':
   col={'02 Power':'435461','01 Controller and BLDC':'294a54','03 Front corner':'626674','04 Rear corner':'555568'}.get(name,col)
  if kind in (1,5) and grp=='corner' and name=='2784':col='7b8b9c'
  vv=(v-ctr)@mat*sc+[W/2,H/2,0]
  if vv[:,0].min()>W or vv[:,1].min()>H or vv[:,0].max()<0 or vv[:,1].max()<0: continue
  color=np.array(list(bytes.fromhex(col)),float)
  draw(np.ascontiguousarray(vv),f,color,d,rgb)
 inside=(d>-14990)
 # Shade the CAD surfaces by local depth and accentuate edges at hard steps.
 shade=np.ones_like(d)
 d2=d.copy();d2[~inside]=np.median(d[inside])
 for dist in [4,15,38]:
  blur=gaussian_filter(d2,dist*.4)
  shade-=np.minimum(.135,np.maximum(0.,(blur-d)*.018))
 shade*=1-.42*np.clip((maximum_filter(d,3)-minimum_filter(d,3))/5,0,1)
 rgb*=shade[:,:,None]
 pix=np.concatenate([np.clip(rgb,0,255).astype('uint8'),np.uint8(inside[...,None])*255],axis=2)
 a=Image.fromarray(pix).resize((w,h),Image.Resampling.LANCZOS)
 a.save(key+'.webp',quality=84,method=5)
 a.resize((520,int(520*h/w)),Image.Resampling.LANCZOS).save(key+'-check.png')
 print(key,Path(key+'.webp').stat().st_size,flush=True)
if __name__=='__main__':
 view('bay',1110,1300,[-195,158,-525],420,kind=0)
 view('corner',1030,795,[-324,335,-510],141,kind=1)
 view('access',1030,795,[-324,335,-510],141,kind=5)
 view('mounts',1050,1050,[-195,195,-520],415,kind=2)
 view('dual',1080,710,[-120.58,34,-517],96,kind=4)
 view('isolate',940,720,[-327,339,-510],138,(.29,-.56),kind=7)
 view('pair',980,577,[-120.58,34,-517],90,(-.23,.64),kind=9)
 view('proposal',1110,1300,[-195,158,-525],420,kind=3)
