import numpy as np, cadquery as cq,os,sys,csv,math,pickle
from pathlib import Path
out=Path('../outputs/R2 250/Internal cameras')
out.mkdir(exist_ok=True)
printdir=out/'Print';printdir.mkdir(exist_ok=True)
def unit(a):
 a=np.array(a,float);return a/np.linalg.norm(a)
X,Y,Z=np.eye(3)
front=np.array([-195,0,-40])
L=np.array([-390,0,-40])
R=np.array([0,0,-40])
P=np.array([-380,0,-200]);Q=np.array([-10.0003,0,-200])
# base, inward in plane of frame, direction of projection off mount, horizontal aim, pitch
config=[
('A',L+Y*100,X,-Z,[183,79,0],36),
('B',R+Y*105,-X,-Z,[-183,79,0],36),
('C',R+Y*272,-X,-Z,[-185,-120,0],34),
('D',front,Y,-Z,[0,1,0],48),
('E',P,Y,X,[172,155,0],4),
('F',Q,Y,-X,[-172,155,0],4)]
# start of illuminated tape, along extrusion, inward, length
bars=[('L1',L+Y*23,Y,X,50),('L2',R+Y*23,Y,-X,50),('L3',front-X*132,X,Y,100),('L4',front+X*32,X,Y,100),('L5',R+Y*137,Y,-X,100),('L6',R+Y*308,Y,-X,50)]
def axes(c):
 id,o,t,n,aim,tilt=c
 f=unit(aim)*np.cos(np.radians(tilt))-Z*np.sin(np.radians(tilt))
 h=unit(np.cross(f,Z));v=np.cross(h,f)
 center=o+n*(13.6 if id in "EF" else 20)+t*(.7 if id in 'EF' else 5)
 return center,f,h,v
def place(o,x,n):
 return cq.Plane(origin=tuple(o),xDir=tuple(x),normal=tuple(n))
def block(o,x,n,w,h,d,r=0):
 a=cq.Workplane(place(o,x,n)).box(w,h,d)
 if r:a=a.edges(cq.selectors.ParallelDirSelector(cq.Vector(*n))).fillet(r)
 return a.val()
def cyl(o,n,r,l):return cq.Solid.makeCylinder(r,l,tuple(o),tuple(n))
def hole(s,o,n,r,l):return s.cut(cyl(o,n,r,l))
parts=[];solid=[]
def add(name,s,color,pr=False):
 s=s.clean()
 assert len(s.Solids())==1 and s.isValid(),(name,len(s.Solids()))
 s=s.Solids()[0];parts.append((name,s,color,pr))
def bolt(key,a,n,h):
 # M3 x 8 BHCS and slotted nut. 'a' on 2020 outside slot face
 screw=cyl(a-4*n,n,1.49,8).fuse(cyl(a+4*n,n,2.8,1.7))
 screw=screw.fillet(.85,[e for e in screw.Edges() if np.dot(np.array(e.Center().toTuple())-a,n)>5.69])
 screw=screw.cut(cq.Workplane(place(a+4.55*n,h,n)).polygon(6,2.31).extrude(2).val())
 add(key+' M3x8',screw,'a2adba')
 # flat insertion envelope based on 6 mm extrusion throat
 nut=block(a-3.1*n,h,n,9.8,7.8,2.2,.55)
 nut=hole(nut,a-6*n,n,1.51,6)
 add(key+' slot nut',nut,'666f79')
def camera(c):
 id,o,t,n,aim,tilt=c
 center,f,h,v=axes(c); low=id in 'EF'; rail=unit(np.cross(t,n))
 if low:rail=Z
 # optical datum is glass face. stem joins upper face of the shoe
 b=block(o+2*n+(-12*Z if low else 0),rail,n,(30 if id=='A' else 41) if not low else 40,13 if id=='A' else 16,4,2)
 for k,u in enumerate(([-26,-14] if low else ([-10,10] if id=='A' else [-15,15]))):
  a=o+rail*u
  b=hole(b,a-n,n,1.75,6)
  bolt(id+str(k+1),a,n,rail)
 # 9.5 square through socket with 1.2 mm front stop and rear clearance for flexible lead
 face=center+3.0*f
 housing=block(center-1.4*f,h,f,14,14,9.2,1.6)
 if low:
  # bottom web between back plate and bottom edge. rear opening clear above it
  web=block(o+n*8.55-Z*6.9+Y*.5,Y,Z,10.5,12.9,3.5)
 else:
  web=block(o+n*8+t*3,rail,n,10,8,12,1)
 b=b.fuse(web,housing)
 b=b.cut(block(center-5.55*f,h,f,9.5,9.5,15.3))
 b=hole(b,center+1.95*f,f,3.83,4)
 # FPC outlet, lower wall on rail versions, upper on post
 up=1 if low else -1
 b=b.cut(block(center-5.25*f+v*up*5.8,h,f,9.6,6,4.9))
 add(id+' cradle',b,'272e39',True)
 # EC sensor reference. front shoulder at +2.1 face. native x points back
 add(id+' sensor',block(center-2.305*f,h,f,9,9,.61,.18),'10897e')
 add(id+' optical block',block(center+.05*f,h,f,8.5,8.5,4.10,.4),'141922')
 add(id+' lens',cyl(center+2.1*f,f,3.22,1.99),'46505a')
 add(id+' glass',cyl(center+4.09*f,f,2.55,.22),'167282')
 add(id+' flex connector',block(center-2.98*f,h,f,5.5,1.76,.74),'bb9b61')
def lamp(data):
 key,start,along,i,length=data
 # underside of 2020. LED strip on 40 degree face
 norm=.64278761*i-.76604444*Z;across=.76604444*i+.64278761*Z
 mid=start+along*length*.5
 seat=mid-8.7*Z
 d=length
 # two clamp positions pass beside the lit area
 b=block(mid-Z*2,along,-Z,d+20,16,4,2)
 for j in [-1,1]:
  a=mid+along*j*(d/2+5.25)
  b=hole(b,a+Z,-Z,1.7,6);bolt(key+('a' if j<0 else 'b'),a,-Z,along)
 # continuous wedge, 11.6 mm contact face
 x=6.15
 y=8.7
 # body forms wedge from flat foot to angled tape seat
 path=[(-5.9,-3.6),(5.9,-3.6),(5.9,-y+5.9*.83909963),(-5.9,-y-5.9*.83909963)]
 normal=np.cross(i,Z)
 w=cq.Workplane(place(mid-normal*(d+.4)/2,i,normal)).polyline(path).close().extrude(d+.4).val()
 b=b.fuse(w)
 add(key+' rail wedge',b,'2a313b',True)
 add(key+' aluminium',block(seat+norm*.75,along,norm,d,12,1.5,.7),'8c939c')
 add(key+' COB 4000K',block(seat+norm*2.0,along,norm,d,8,1,.32),'ffbd4a')
 # opal clip-on U section sliding over sink with 0.15 gap
 sec=[(-6.9,0),(-6.9,4.5),(6.9,4.5),(6.9,0),(6.08,0),(6.08,3.35),(-6.08,3.35),(-6.08,0)]
 t=np.cross(across,norm)
 cover=cq.Workplane(place(seat-t*d/2,across,t)).polyline(sec).close().extrude(d).val()
 add(key+' diffuser',cover,'ffe2a4')
def write():
 a=cq.Assembly(name='70 Internal vision')
 rec=[]
 for i,(k,s,c,pr) in enumerate(parts):
  a.add(s,name=k,color=cq.Color(*[q/255 for q in bytes.fromhex(c)]))
  v,f=s.tessellate(.012,.17);rec.append((k,np.array([p.toTuple() for p in v]),np.array(f),c))
  if pr:s.exportStl(str(printdir/(k+'.stl')),.012,.09)
 pickle.dump(rec,open('inner.pkl','wb'))
 a.export(str(out/'70 Internal vision.step'))
 print('done',len(parts),flush=True)
if __name__=='__main__':
 for c in config:camera(c)
 for b in bars:lamp(b)
 write()
