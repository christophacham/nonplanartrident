from article import *
from top import anchors
from pick import line,xyz
from hardware import roundedband,pi_straps,tag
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
