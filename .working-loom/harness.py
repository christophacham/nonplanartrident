"""R2 250, global printer mm. Rounded tangential runs, setup and naming."""
from pathlib import Path
import json, numpy as np,math,sys,os
from math import cos,sin,pi
from scipy.spatial import cKDTree
sys.path[:0]=[str(Path(__file__).resolve().parent/p) for p in ('../.working-wire-headers','../.working-wire-motion')]
palette=dict(live='90542E',sw='B97850',neutral='1675CF',earth='37B538',tracer='FFEB14',red='ED292C',gnd='242227',black='242227',five='ED292C',motor='242329',sky='7FB9EE',sleeve='353C46',yellow='FFE12A',white='EEF3EE',green='53CC50',ribbon='D5DCE8',orange='FB922D',usb='333744',ties='9BA4B1',ferrule='D2DAE1',silver='999FA8',violet='AF74EE',touch='EDAF58',spare='67717C')
R={};T=[]
def vec(a):return np.array(a,dtype=float)
def unit(a):return a/np.linalg.norm(a)
def rounded(pts,radius):
 p=vec(pts);pp=[p[0]]
 for w in p[1:]:
  if np.linalg.norm(w-pp[-1])<1.e-5:continue
  if len(pp)>1 and unit(w-pp[-1])@unit(pp[-1]-pp[-2])>.999999:pp.pop()
  pp.append(w)
 p=np.array(pp);segments=[];last=p[0];smooth=[last];rads=[]
 def ln(pt):
  nonlocal last
  if np.linalg.norm(pt-last)>.001:
   segments.append([last,pt]);smooth.append(pt);last=pt
 for i,(a,b,c) in enumerate(zip(p,p[1:],p[2:])):
  u=unit(a-b);v=unit(c-b);theta=np.arccos(np.clip(u@v,-1,1))
  if theta>pi-.002:ln(b);continue
  if theta<.01:raise ValueError(('turn',a,b,c))
  wish=radius[i] if isinstance(radius,list) else radius
  dist=min(wish/math.tan(theta/2),np.linalg.norm(b-a)*(.97 if i==0 else .43),np.linalg.norm(c-b)*(.97 if i+3==len(p) else .43))
  r=dist*math.tan(theta/2)
  rads.append(r)
  h=unit(u+v);o=b+h*r/math.sin(theta/2);p0=b+dist*u;p1=b+dist*v;mid=o-h*r
  ln(p0);segments.append([p0,mid,p1])
  for w in np.linspace(0,pi-theta,max(4,math.ceil((pi-theta)/.17)+1))[1:]:smooth.append(o+(p0-o)*cos(w)-r*u*sin(w))
  last=p1
 ln(p[-1])
 return segments,np.array(smooth),min(rads+[999])
def add(id,group,label,color,diameter,points,bend=6,**kw):
 assert id not in R,id
 seg,sm,rad=rounded(points,bend)
 if rad<=diameter*.5+.05:print('BEND',id,round(rad,2),diameter,flush=True)
 R[id]=dict(id=id,group=group,label=label,key=color,color='#'+palette[color],diameter=diameter,points=sm,length=np.linalg.norm(np.diff(sm,axis=0),axis=1).sum(),path=vec(points),radius=rad,segments=seg,bend=bend,**kw)
def tie(id,point,axis,radius,**kw):
 T.append((id,vec(point),unit(vec(axis)),radius,kw))
def pair(prefix,group,label,colors,d,pts,offset=(0,0,2.6),bend=8):
 for i,co in enumerate(colors):
  add(prefix+str(i+1),group,label+' '+co,co,d,vec(pts)+vec(offset)*i,bend)
def pack(name='view.json'):
 data=[]
 for id,o in R.items():
  row={k:o[k] for k in ('id','group','label','color','diameter')}
  row.update(points=np.round(o['points'],3).tolist(),length=round(o['length'],2));data.append(row)
 Path(name).write_text(json.dumps(data))
def detailed(o,ds=1.0):
 pts=o['points'];return np.vstack([*(np.linspace(x,y,max(1,math.ceil(np.linalg.norm(y-x)/ds)),endpoint=False) for x,y in zip(pts,pts[1:])),pts[-1]])
def pairs(limit=.18,skip=()):
 names=[k for k,o in R.items() if o['group'] not in skip]
 pts=[detailed(R[k],.55) for k in names]
 b=np.array([[p.min(0)-R[k]['diameter']/2,p.max(0)+R[k]['diameter']/2] for p,k in zip(pts,names)])
 t=[cKDTree(p)for p in pts];bad=[]
 for i,k in enumerate(names):
  for j in np.nonzero(np.all(b[:,1]+limit>b[i,0],1)&np.all(b[:,0]-limit<b[i,1],1))[0]:
   if j<=i:continue
   l=names[j]
   if min(np.linalg.norm(pts[i][e]-pts[j][f]) for e in [0,-1] for f in [0,-1])<.05:continue
   d,ix=t[j].query(pts[i]);g=d.min()-(R[k]['diameter']+R[l]['diameter'])/2
   if g<limit:bad.append((k,l,round(float(g),2),tuple(map(int,np.round(pts[i][np.argmin(d)])))))
 return bad
