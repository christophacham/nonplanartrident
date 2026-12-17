from finalstudy import *
from pathlib import Path
from imxpose import setup
import pickle
def read(name):return pickle.load(open(name+'.pkl','rb'))
def fuse(rows):
 vv=[];ff=[];i=0
 for v,f in rows:
  vv.append(v[:,:3]);ff.append(f+i);i+=len(v)
 return np.vstack(vv),np.vstack(ff)
v,f=D['fixed']
kc=np.array([int(i,16)for i in ['788C9B','AAB8C3','242E38','79452C','1CB6AB','5A6874','15B5AE','354352','CE1327','929FA8']])
keep=~np.isin(np.rint(255*v[:,6:]).astype(int)@[65536,256,1],kc)
refs=read('imx')+read('p73')
src=[(m,n)for _,m,n,c in refs]
# Wire guide volume omitted from old fixed mesh
def cube(c,b):
 from itertools import product
 from scipy.spatial import ConvexHull
 p=np.array(c)+np.array(b)*np.array(list(product([-.5,.5],repeat=3)))
 return p,ConvexHull(p).simplices
src+=[cube([-277.8,368.4,-342],[77.6,22.4,310])]
src+=[(w,n)for j,k,w,n,c in read('pbed-select') if k.startswith('Mellow') and 'lead' not in k]
fixed=tri(v,f[keep[f[:,0]]]);kit=tri(*fuse(src));beam=tri(*D['beam'])
heads={k:read('illum/'+k)for k in ['cpap','4010']}
headsGeo={k:tri(*fuse([(m,n)for l,m,n in rows])) for k,rows in heads.items()}
tip0=np.array([-195.004,153.251,-205.449]);zfirst=-205.65
ledO=np.array([-195.004,137.251,-194.9488]);ledN=unit(np.array([0.,15.,-10.7]))
leds=[]
for s in range(16,27,2):
 v1=next(x for n,x,t in heads['cpap'] if n=='78-'+str(s));leds.append((v1.min(0)+v1.max(0))/2+ledN*.10)
leds=np.array(leds)
def axes(p,a,b):
 a,b=np.radians([a,b]);d=np.array([np.sin(a)*np.cos(b),np.cos(a)*np.cos(b),-np.sin(b)])
 return np.array(p),np.array(p)+d*250
cams={k:(*axes(p,a,b),np.degrees(2*np.arctan(2.784/m)))for k,(p,a,b,m)in setup.items()}
cams['73']=(*axes([-107,351,-200],204,1.6),77.)
camlist=[project(*v) for v in cams.values()]
def visible(sc,p,v,shift=0):
 return cast(sc,p-shift,v)['tfar']>0.99996
def reach(lights,q,n):
 p=np.repeat(lights,len(q),0);vec=np.tile(q,(len(lights),1))-p
 return p,vec,((vec*np.tile(n,(len(lights),1))).sum(1)<0)
def sides(xy,k):
 d=np.r_[xy-[125,122.451],0];b=[0,d[1],0]
 if k=='cpap':sc=tri(*mobile(xy))
 else:
  h=read('phead-select')
  sc=tri(*fuse([(v,f) for i,l,v,f,c in h if i==1]))
 return d,b,sc
# Luminous segments specified in printer coordinates, plus normal facing target, nominal diffuser width
X,Y,Z=np.eye(3);target=[-195,155.8,-228]
def make_bars():
 bars={}
 def bar(id,c,axis,l,w,focus=target):
  c=np.array(c,float);n=focus-c;n=unit(n-axis*(axis@n))
  bars[id]=(c,axis,l,n,w)
 bar('front',[-195,-18,-64],X,300,32)
 bar('left',[-413,154,-77],Y,250,36)
 bar('right',[16,154,-77],Y,250,30)
 bar('rearL',[-290,386,-74],X,120,30)
 bar('rearR',[-97,386,-74],X,120,30)
 bar('lowsL',[-420,162,-190],Y,250,15)
 bar('lowsR',[30,162,-190],Y,250,15)
 bar('frontL',[-373,-25,-232],Z,180,20)
 bar('frontR',[-17,-25,-232],Z,180,20)
 bar('sideL',[-437,222,-96],Y,150,20)
 bar('sideR',[35,231,-145],Y,150,20)
 bar('backL',[-350,325,-204],Z,64,15)
 bar('backR',[-60,324,-230],Z,80,15)
 bar('lowerF',[-195,-47,-158],X,260,18)
 bar('frontW',[-195,-15,-88],X,270,25)
 return bars
bars=make_bars()
def points(k,num=7,wid=1):
 c,axis,l,n,w=bars[k]
 return c+axis*(np.arange(num)[:,None,None]-(num-1)/2)*l/num+np.cross(n,axis)*(np.arange(wid)[None,:,None]-(wid-1)/2)*w/wid
def qbars(keys,num=7,wid=1):
 ls=np.vstack([points(k,num,wid).reshape(-1,3)for k in keys])
 return ls,np.repeat(np.array([bars[k][3]for k in keys]),num*wid,axis=0)
def staticclear(p,d):
 return visible(fixed,p,d)&visible(kit,p,d)
def headset(xy,k):
 d=np.r_[xy-[125,122.451],0]
 return d,[0,d[1],0]
if __name__=='__main__':
 print('led',leds-ledO)
 from scipy.spatial import cKDTree
 for k in bars:
  loc=points(k,11,3).reshape(-1,3);m=[]
  for p,r,w in camlist:
   v=(loc-p)@r.T;visiblecam=np.all(abs(v[:,:2])<v[:,2:3]*w,1)
   m.append(round(100*np.mean(visiblecam&staticclear(np.broadcast_to(p,loc.shape),loc-p))))
  print(k,m)
