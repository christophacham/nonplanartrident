"""R2 250, global printer mm. Rounded tangential runs, setup and naming."""
from pathlib import Path
import json, numpy as np,math,sys,os
from math import cos,sin,pi

os.chdir(Path(__file__).resolve().parent)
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


import cadquery as cq
def vec3(p):return cq.Vector(*[float(x) for x in p])
def ring(center,axis,r,w=.78,L=2.55):
 d=vec3(axis);p=vec3(center)-d*L*.5
 return cq.Solid.makeCylinder(r,L,p,d).cut(cq.Solid.makeCylinder(r-w,L+.24,p-d*.12,d)).Solids()[0]
def shape(o):
 es=[]
 for e in o['segments']:
  vs=[vec3(p) for p in e]
  es.append(cq.Edge.makeLine(*vs) if len(e)==2 else cq.Edge.makeThreePointArc(*vs))
 path=cq.Wire.assembleEdges(es)
 section=cq.Wire.makeCircle(o['diameter']*.5,es[0].startPoint(),es[0].tangentAt(0))
 return cq.Solid.sweep(section,[],path,makeSolid=True,isFrenet=False)
def makecables(log=True):
 ass=[];Path('solids').mkdir(exist_ok=True)
 for k,o in R.items():
  try:
   import hashlib
   key=hashlib.md5(repr((o['diameter'],o['path'].tolist(),o['bend'])).encode()).hexdigest()[:10]
   path='solids/'+k+key+'.brep'
   if Path(path).exists():a=cq.Shape.importBrep(path)
   else:
    a=shape(o)
    vol=a.Volume()
    err=abs(vol/(o['length']*math.pi*(o['diameter']/2)**2)-1)
    if not (a.isValid() and len(a.Solids())==1 and err<.025):
     print('BAD',k,a.isValid(),err,len(a.Solids()),flush=True);continue
    a.exportBrep(path)
   ass.append((k+' '+o['label'],a,o['color'],o['group']))
  except Exception as e:print('ERROR',k,str(e)[:135],flush=True)
 print('CAD sweeps',len(ass),'of',len(R),flush=True)
 return ass


def basis(axis):
 u=unit(np.cross(axis,[0,0,1] if abs(axis[2])<.8 else [1,0,0]))
 return u,np.cross(axis,u)
def tag(t,p,a,r,w=.60,L=2.45,group='Ties',color='#929CA6',desc='bundle wrap'):
 u,v=basis(a);c=ring(p,a,r,w,L)
 loop=[p+(r-w/2)*(u*np.cos(t)+v*np.sin(t)) for t in np.linspace(0,2*pi,33)]
 return (t+' '+desc,c,color,group),dict(id=t,group=group,label=desc,color=color,diameter=1.25,points=np.round(loop,3).tolist(),length=round((r-.3)*pi*2,2))
def roundedband(k,point,l,w,h,corner,thick=.87,axis='y',name='Deck bridge'):
 # A closed flat strap seated around the root with its head on the service side.
 x,y,z=point
 def solid(dx,dz,rad,wt):
  a=cq.Workplane('XY').box(dx,wt,dz).edges('|Y').fillet(rad).val()
  return a
 b=solid(w,h,corner,l).cut(solid(w-2*thick,h-2*thick,corner-thick,l+.5))
 head=cq.Workplane('XY').box(5,l+1.45,3.5).edges('|Y').fillet(.62).translate((0,0,-h*.5-1.55)).val()
 b=b.fuse(head).clean().translate((x,y,z))
 assert b.isValid() and len(b.Solids())==1
 v=[]
 for j,(a,s) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
  for ang in np.linspace(pi*j/2,pi*(j+1)/2,7):
   v.append([x+a*(w/2-corner)+(corner-thick*.5)*np.cos(ang),y,z+s*(h/2-corner)+(corner-thick*.5)*np.sin(ang)])
 v.append(v[0])
 return (k+' '+name,b,'#A4A9AF','Ties'),dict(id=k,group='Ties',label=name,color='#A4A9AF',diameter=1.6,points=np.round(v,3).tolist(),length=round(sum(np.linalg.norm(np.diff(v,axis=0),axis=1)),2))
def pi_straps():
 # Sweep the same width through the two 51C undercuts. Upper closure represents the loose fitted loop.
 for j,(l,r,y,h) in enumerate([(-328.34,-311.09,5.1,12.1),(-307.5,-293.5,-1.65,18.0)]):
  base=-574.4
  b=cq.Workplane('XY').box(r-l+1,3.6,h+3.95).edges('|Y').fillet(3.9).val().cut(cq.Workplane('XY').box(r-l-1,4.5,h+1.95).edges('|Y').fillet(2.9).val())
  # The upper section fans to follow the cable turn above the shelf.
  if j==1:dx0=-4.55;dx1=7.75
  else:dx0=.0;dx1=-3.1
  d=.62
  def side(off):
   L=l-off;U=r+off;zz=base-3.45-off
   a=cq.Workplane('XZ',origin=(0,y+1.8,0)).moveTo(L,base-.05).threePointArc((l+3.4-(3.4+off)/2**.5,base-.05-(3.4+off)/2**.5),(l+3.4,zz)).lineTo(r-3.4,zz).threePointArc((r-3.4+(3.4+off)/2**.5,base-.05-(3.4+off)/2**.5),(U,base-.05))
   return a.lineTo(U+dx1,base+h+off-3).lineTo(U+dx1-3,base+h+off).lineTo(L+dx0+3,base+h+off).lineTo(L+dx0,base+h+off-3).close().extrude(3.6 if off>0 else 4.4).val()
  b=side(d).cut(side(-d).translate((0,.4,0))).clean()
  hd=cq.Workplane('XY').box(5.5,5.2,3.7).edges('|Y').fillet(.6).translate(((l+r+dx0+dx1)/2,y,base+h+1.8)).val()
  b=b.fuse(hd).clean()
  assert b.isValid() and len(b.Solids())==1
  pts=[[l,y,base],[l+1,y,base-2.55],[l+3.4,y,base-3.45],[r-3.4,y,base-3.45],[r-1,y,base-2.55],[r,y,base],[r+dx1,y,base+h-3],[r+dx1-3,y,base+h],[l+dx0+3,y,base+h],[l+dx0,y,base+h-3],[l,y,base]]
  k='TU'+str(j+1);label='Pi tie '+str(j+1)+' at 51C'
  yield (k+' '+label,b,'#A4A9AF','Ties'),dict(id=k,group='Ties',label=label,color='#A4A9AF',diameter=1.6,points=pts,length=round(sum(np.linalg.norm(np.diff(pts,axis=0),axis=1)),2))

def anchor(k,side,z,width=2.50,th=.82,h=8.25):
 # Curved path inside the slotted frame anchor, open from either end along Y.
 cx=-370.3 if side<0 else -19.7
 cy=390.1
 def d(r):
  a=cq.Workplane('XY').moveTo(0,r).threePointArc((-r,0),(0,-r)).lineTo(1.,-r).radiusArc((4.,3.-r),-3.).lineTo(4.,r-3).radiusArc((1,r),-3.).close().extrude(width).val()
  return a
 def body(r,x,dz):
  a=cq.Workplane('XY').moveTo(0,r).threePointArc((-r,0),(0,-r)).lineTo(.16,-r).lineTo(x,1.-r).lineTo(x,r-1.).lineTo(.16,r).close().extrude(width+2*dz).val().translate((0,0,-dz))
  return a
 b=body(h+th/2,3.85+th/2,0).cut(body(h-th/2,3.85-th/2,.1))
 head=cq.Workplane('XY').box(2.9,4.6,4.1).edges('|Z').fillet(.5).translate((5.55,0,width/2)).val()
 b=b.fuse(head).clean()
 assert b.isValid() and len(b.Solids())==1
 if side>0:b=b.mirror('YZ')
 b=b.translate((cx,cy,z-width/2))
 a=np.linspace(pi/2,pi*1.5,41);v=np.vstack([np.c_[np.cos(a)*h,np.sin(a)*h],[[.2,-h],[3.8,1-h],[3.8,h-1],[.2,h],[0,h]]])
 pts=np.c_[cx-side*v[:,0],cy+v[:,1],z+np.zeros(len(v))]
 return (k+' Frame channel',b,'#89939E','Frame ties'),dict(id=k,group='Frame ties',label='Through the rear post anchor',color='#89939E',diameter=1.3,points=pts.tolist(),length=round(np.linalg.norm(np.diff(pts,axis=0),axis=1).sum(),2))
def anchors():
 return [anchor('R'+str(2*j+(1 if i==-1 else 2)),i,z)for i in [-1,1] for j,z in enumerate([-226.973,-346.973,-466.973])]


def line(h):
 # X = across web, d = distance down from print face
 r=min(3.,h-8.05)
 t=np.linspace(0,np.pi/2,13)
 a=np.array([*[(1.85+3.55*np.sin(v),7.85-3.55*np.cos(v)) for v in t],*[(5.4-r+r*np.cos(v),h-r+r*np.sin(v))for v in t]])
 return np.vstack([a,a[::-1]*[-1,1],a[0]])
def xyz(i,p):
 return np.c_[C[i][None,:]+p[:,0,None]*U[i]+p[:,1,None]*V[i],-500-p[:,2]]

def drawn(i,H):
 w=2.8;th=.82
 r=min(3.,H-8.05)
 def outer(a):
  u=3.55+a;v=r+a;dx=5.4+a;dz=H+a
  t=2**-.5
  return (cq.Workplane('XZ',origin=(0,w/2 if a>0 else w/2+.2,0)).moveTo(-1.85,4.3-a).lineTo(1.85,4.3-a).threePointArc((1.85+u*t,7.85-u*t),(dx,7.85)).lineTo(dx,H-r).threePointArc((5.4-r+v*t,H-r+v*t),(5.4-r,dz)).lineTo(-5.4+r,dz).threePointArc((-5.4+r-v*t,H-r+v*t),(-dx,H-r)).lineTo(-dx,7.85).threePointArc((-1.85-u*t,7.85-u*t),(-1.85,4.3-a)).close().extrude(w if a>0 else w+.4).val())
 b=outer(th/2).cut(outer(-th/2))
 hd=cq.Workplane('XY').box(4.1,4.0,2.15).edges('|Y').fillet(.36).translate((0,0,H+1.23)).val()
 b=b.fuse(hd).clean().rotate((0,0,0),(1,0,0),180).rotate((0,0,0),(0,0,1),-float(P[i,2])).translate((*C[i],-500))
 assert b.isValid() and len(b.Solids())==1
 return b
def natural(i,h):return xyz(i,np.c_[line(h)[:,0],np.zeros(len(line(h))),line(h)[:,1]])
def hextie(c):
 i=c['i'];h=c['h']
 k='HX%03d'%i;name='Deck web '+' '.join(c['w'])
 pts=natural(i,h)
 return (k+' '+name,drawn(i,h),'#9daab7','Deck ties'),dict(id=k,group='Deck ties',label=name,color='#9daab7',diameter=1.48,points=pts.round(4).tolist(),length=round(np.linalg.norm(np.diff(pts,axis=0),axis=1).sum(),2))
def special():
 ans=[]
 for k,x,y,low in [('TD130',-203.55,130,-520.5),('TD276',-203.55,276,-522.75),('TLF1',-342,246,-519),('TLF2',-342,158,-523.3)]:
  high=-508.78;h=high-low
  ans.append(roundedband(k,(x,y,(low+high)/2),3.5,13.0 if k.startswith('TD')else 10.5,h,2.32 if k.startswith('TD')else 3.6,thick=.72 if k.startswith('TD')else .87))
 ans.extend(list(pi_straps()));ans.extend(anchors())
 return ans
def marker():
 data=[]
 for k,o in R.items():
  if o['key']!='earth':continue
  q=[s for s in o['segments'] if len(s)==2 and np.linalg.norm(s[1]-s[0])>8]
  for j,(p,e) in enumerate(q):
   if j%2 and j!=len(q)-1:continue
   data.append(tag('PE'+k+str(j),(p+e)*.5,unit(e-p),o['diameter']/2+.09,.085,3.5,'Mains','#FFF200','PE yellow identification'))
 return data

def revised():
 global P,C,U,V
 data=json.loads(Path("Controls.json").read_text())
 P=np.array(data["webs"])
 C=P[:,:2]*[-1,1]+[-195,195];Angles=np.radians(-P[:,2]);U=np.stack([np.cos(Angles),np.sin(Angles)],axis=1);V=U[:,::-1]*[-1,1]
 for d in data["routes"]:
  add(d["id"],d["group"],d["label"],d["key"],d["diameter"],d["points"],d["bend"])
 return data
def hw():
 data=json.loads(Path("Controls.json").read_text())
 return [hextie(q) for q in data["ties"]]+[a for a in special() if a[1]['id']!='TU1']+[a for a in marker() if a[1]['id'] not in data["omitStripes"]]

def output():
 revised()
 ass=makecables();assert len(ass)==len(R)
 pack()
 h=hw()
 raw=json.loads(Path('view.json').read_text());raw.extend([a[1] for a in h]);Path('view.json').write_text(json.dumps(raw))
 ass.extend([a[0] for a in h])
 print('parts',len(ass),flush=True)
 model=cq.Assembly(name='61 Deck routed wiring')
 for name,s,col,grp in ass:
  c=[int(col[n:n+2],16)/255 for n in (1,3,5)]
  model.add(s,name=name,color=cq.Color(*c))
 model.export('61 Deck routed wiring.step',write_pcurves=False)
 print('EXPORTED',flush=True)
if __name__=='__main__':output()
