from screen import *
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
from PIL import Image
from scipy.interpolate import BSpline
import meshoptimizer as mo
from collections import defaultdict
exec((old/'hw/graphics3.py').read_text().split('def mesh(m,num):')[1].split('def export(name')[0].strip('\n').replace(' v=m.copy()', 'def small(m,num):\n v=m.copy()',1))
A=defaultdict(list)
red='df202c'; steel='9baab8';graph='303b49';blk='222a32';carbon='343d48';orange='ff8b29';mint='37bda9'
def add(tag,col,m,n=0):
 if n and len(m.faces)>n:m=small(m,n)
 if len(m.faces):A[tag,col].append(m)
def frame3():
 for t in [10,40,41,50,51,52,56,'cf']:
  for i,n,col,b,m in hw(t):
   typ='Frame'
   span=max(b[3:]-b[:3])
   color=graph
   limit=4200 if span>120 else (1850 if span>30 else 500)
   if t==10:
    if '16 R2 spool' in n or i in (576,577,578,579,584,585,586,587,588,617) or 'T-Nuts' in n:continue
    if '14 R2 feet' in n and b[4]<45 and b[2]<-510:continue
    if span<7 and b[2]<-205:continue
    if 261<=i<=268:typ='Slide'
    elif 157<=i<=271 or 287<=i<=292 or 334<=i<=346:typ='Gantry'
    if i in [361,362]:continue
    color={'f00000':red,'191919':blk,'a0a0a0':'697786','cbcbcb':steel,'f3cb7c':'bb9253','63666a':'444c56'}.get(col,graph)
    if i==480:typ='Post'
    if i in range(103,130):typ='Idler';limit=9500
    if '12 R2 frame' in n:color='303944' if span>200 else '57626f'
    if '15 R2 rear' in n:color='232c35'
    if '13 R2 Z' in n and span>240 and max((b[3:]-b[:3])[:2])<10:color=steel
    if '14 R2 feet' in n and b[2]<-588:color=red
   if t==41:
    if i not in (12,15,16,22,20):continue
    color=red if i in (15,16,20) else blk
   if t==51 and i==0:continue
   if t==52:
    if i not in (12,14,47):continue
    color=blk if i==47 else '68808d'
   if t in [51,'cf']:color=red if 'pad' in n else carbon;limit=20000
   if t==40:color='334957' if i%2==0 else blk;limit=11500
   add(typ,color,m,limit)
 path=root/'outputs/R2 250/20 R2 magnetic lift.step'
 ss=cq.importers.importStep(str(path)).val().Solids()
 print('bed',len(ss),bounds(ss[0]),flush=True)
 for i,solid in enumerate(ss):
  m=mesh(solid)
  col='738796' if i==0 else ('b5c1ca' if i==5 else ('465967' if max(m.extents)>70 else '657480'))
  add('Level bed',col,m,6500 if max(m.extents)>70 else 750)
def head3():
 for k,m in H.items():
  if k=='H50':continue
  col='586572'
  if k in ('sideL','sideR','bridge'):col='333e49'
  elif k in ['H56','H35','H26','H34']:col='424c59'
  elif k in ['C0','H44','H46']:col=red
  elif k in ['H0','H1','H54','Nebula']:col='222833'
  elif k in ['H4','H55']:col='a28060' if k=='H55' else '383e46'
  elif k in ['H16','H17','H18','C2','C4']:col='c99556'
  elif k.startswith('H') or k.startswith('C'):col='88929e'
  name='Caddy' if k in ['H46','H48','H52','H47'] else 'Head'
  add(name,col,m,28000 if max(m.extents)>29 else 3300)
 for name,(g,col,loc) in getParts('36').items():add('Head',col,mesh(g),2500)
 for name in ['Cut end - 9 mm grip boot','Toolhead - red cuff band']:
  g=read('P'+name).translate(tuple(-origin))
  add('Head',blk if name.startswith('Cut end') else red,mesh(g),3000)
 add('Lever',red,H['H50'])
 for j,o in enumerate(d):add('Dock' if j==0 else ('Pad' if j==1 else 'Fixings'), ['364655',mint,steel,steel][j],M(o))
 for j,o in enumerate(s):add('Shoe' if j<2 else 'Shoe screws',orange if j<2 else '586876',M(o))
def wire(p,r,n=14):
 u=np.gradient(p,axis=0);u/=np.linalg.norm(u,axis=1)[:,None]
 a=np.linspace(0,2*np.pi,n,endpoint=False)
 v=np.cross(u,np.array([.58,.3,.73]));v/=np.linalg.norm(v,axis=1)[:,None]
 for i in range(1,len(v)):
  v[i]=v[i-1]-u[i]*v[i-1].dot(u[i]);v[i]/=np.linalg.norm(v[i])
 w=np.cross(u,v)
 xyz=p[:,None,:]+np.array(r).reshape(-1,1,1)*(v[:,None,:]*np.cos(a)[None,:,None]+w[:,None,:]*np.sin(a)[None,:,None])
 ii=np.arange(len(p)*n).reshape(-1,n)[:-1];jj=np.roll(ii,-1,axis=1)
 faces=np.vstack((np.stack([ii,jj,ii+n],-1).reshape(-1,3),np.stack([jj,jj+n,ii+n],-1).reshape(-1,3)))
 return tm.Trimesh(xyz.reshape(-1,3),faces,process=False)
def hose(p):
 from scipy.interpolate import CubicSpline
 def fit(tag):
  z=np.load(tag+'.npz')
  q=(p-datum)[:2]/25;ctrl=z['ctrl'].reshape(11,11,-1,3)
  x,y=q;k,l=int(x),int(y);a=x-k;b=y-l
  P=((1-a)*ctrl[k]+a*ctrl[k+1]);P=(1-b)*P[l]+b*P[l+1]
  m=len(P)
  return BSpline(np.r_[np.zeros(3),np.arange(m-2),np.full(3,m-3)],P,3)(np.linspace(0,m-3,785))
 h=fit('motion496');v=fit('bundled')
 c=np.r_[0,np.cumsum(np.linalg.norm(np.diff(h,axis=0),axis=1))]
 h= np.vstack((h,CubicSpline([0,1,2,3],[h[-1],[-142,363.4,-236],[-112,359,-305],[-101,355,-355]],bc_type=((1,[0,0,-75]),(1,[6,0,-60])))(np.linspace(0,3,300)[1:])))
 v=np.r_[v,CubicSpline([0,1,2],[v[-1],[-159,363.4,-305],[-165.5,364,-402]])(np.linspace(0,2,140)[1:])]
 a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(h,axis=0),axis=1))]
 add('Hose','d7d9d3',wire(h,8.91+.62*np.cos(a*2*pi/4.35),24))
 add('Hose','19212c',wire(v,3))
 for k,i in enumerate([74.44,166.44,258.42]):
  j=np.argmin(abs(a-i))
  add('Hose',red,wire(h[j-5:j+6],11.15,24))
  close=np.linalg.norm(v-h[j],axis=1).argmin()
  add('Hose',red,wire(v[close-5:close+6],5.2))
  add('Hose',red,wire(np.linspace(h[j],v[close],3),3.2))
 print('hose',c[-1],h[0],v[0])
def group():
 frame3();head3();hose(pos(0))
 G={k:normals(tm.util.concatenate(ms)) for k,ms in A.items()}
 pickle.dump(G,open(work/'scene.pkl','wb'))
 print('scene',len(G),sum(len(m.faces) for m in G.values()),flush=True)
 return G
def call(a=0,x=xb,ofs=0,focus=False,extra=True):
 G=pickle.load(open(work/'scene.pkl','rb')) if (work/'scene.pkl').exists() else group()
 p=pos(a,x,ofs);delta=p-origin
 L={}
 for key,m in G.items():
  k,col=key
  if focus and k in ['Frame','Level bed','Hose','Gantry','Slide']:continue
  if k in ['Lever','Shoe','Shoe screws']:m.apply_transform(rot(a));m.apply_translation(p)
  elif k=='Head':m.apply_translation(p)
  elif k=='Caddy':m.apply_translation(p+[0,10*sin(radians(a))+1.744*(1-cos(radians(a))),0])
  elif k=='Slide':m.apply_translation(delta)
  elif k=='Gantry':m.apply_translation([0,delta[1],0])
  elif k=='Hose' and abs(delta[1]-(39-origin[1]))>1.5:continue
  L[key]=m
 return L
def glb(G):
 sc=tm.Scene()
 for (key,color),obj in G.items():
  obj=obj.copy().apply_transform(tm.transformations.rotation_matrix(-np.pi/2,[1,0,0])@np.diag([.001,.001,.001,1])@T([195,-195,300]))
  obj.visual=tm.visual.TextureVisuals(material=tm.visual.material.PBRMaterial(name=color,baseColorFactor=list(bytes.fromhex(color))+[255],metallicFactor=.27 if color==steel else .06,roughnessFactor=.56,doubleSided=True))
  sc.add_geometry(obj,node_name=key+' '+color,geom_name=key+' '+color)
 fn=outdir/'Trident - first contact.glb'
 sc.export(fn)
 print('glb',fn.stat().st_size,len(tm.load_scene(fn).geometry),flush=True)
if __name__=='__main__':glb(call())
