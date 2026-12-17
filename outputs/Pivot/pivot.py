from refs import *
from motion import *
P,D=geo(110,80,122,52)
BED=48.
PRINT=BED+8.6
MOUNTS=[(-120.,-85.),(120.,-85.),(0.,120.)]
NUT=np.array([[-162.9964,-123.7985],[162.9964,-123.7985],[.1,194.302]])
BLOC=np.array([[-195.,-135.8],[195.,-135.8],[0.,214.2]])
ZB=-18.
LEVEL=45.
ENDS=[(-26.,54.),(-26.,54.),(-42.5,52.5)]
capXY=12*unit([45,135,225,315])
def move(g,p):return g.translate(tuple(p))
def spin(g,d):return g.rotate((0,0,0),(0,0,1),degrees(atan2(d[1],d[0])))
def at(g,p,d=None):return move(spin(g,d) if d is not None else g,(*p,0.))
def bar(p,q,w,z0,z1):
 u=np.array(q)-p
 return at(box(0.,np.linalg.norm(u),-w/2,w/2,z0,z1),p,u)
def disk(p,r,z0,z1):return tube(*p,z0,z1,r)
def sph(p,r):return cq.Solid.makeSphere(r,(*p,0),(0,0,1),-90,90)
def cuts(s,arr):return one(s.cut(*arr))
def railholes(i):
 a,b=ENDS[i]; n=4 if i!=2 else 5
 return np.arange(n)*20+(a+b-(n-1)*20)/2
def rail(i):
 a,b=ENDS[i]
 s=box(a,b,-4.5,4.5,24.5,31.)
 holes=[]
 for x in railholes(i):
  holes+=[tube(x,0,24,32,1.75).fuse(tube(x,0,24,28,3))]
 for y in [-4.67,4.67]:holes.append(along(a-1,b+1,y,26.7,1.03))
 return cuts(s,holes)
def block():
 s=rounded(-14.95,14.95,-10,10,21,29,.9).cut(box(-16,16,-4.62,4.62,24.39,30))
 for y in [-4.68,4.68]:s=s.fuse(along(-13,13,y,26.7,.91))
 return cuts(s,[tube(x,y,20,24,1.5) for x in [-5,5] for y in [-7.5,7.5]])
def stud():
 a=rounded(-9.5,9.5,-11.5,11.5,17,21,2.5)
 a=a.fuse(sph([0,0],8),tube(0,0,7.3,17.3,2.9))
 return cuts(a,[tube(x,y,16.5,21.2,1.65) for x in [-5,5] for y in [-7.5,7.5]])
def cap():
 a=tube(0,0,0,5.45,16).cut(sph([0,0],8.04),tube(0,0,-1,8,7.1))
 for x,y in capXY:a=a.cut(tube(x,y,-1,7,1.65),tube(x,y,2.35,7,2.9))
 return [one(a.intersect(box(-18,18,v,w,-1,7))) for v,w in [(-19,-.05),(.05,19)]]
def lower(i):
 p=P[i];n=NUT[i];q=BLOC[i]
 # All dimensions in the machine axes. One machined aluminium carrier with separate split keeper.
 rear=i==2
 low=ZB-(19.95 if rear else 15.95)
 if rear:
  boss=box(-15,15,190,214.2,low,ZB+14)
 else:
  boss=box(-205,-152,-135.8,-109.9,low,ZB+14) if i==0 else box(152,205,-135.8,-109.9,low,ZB+14)
 flats=[boss,disk(n,14,low,ZB+14).intersect(box(-210,210,-135.8,214.2,-60,1)),bar(p,n,27,low,-10),disk(p,16,low,0)]
 a=one(flats[0].fuse(*flats[1:]))
 a=a.cut(sph(p,8.04))
 # Through clearances + M3 tapped hole envelopes for the brass nut and the cap
 h=[disk(n,5.55,low-1,3)]
 h+=[disk(n+v,1.5,low-1,low+10) for v in 8.1315*unit([0,90,180,270])]
 h+=[disk(p+xy,1.5,-10,.5) for xy in capXY]
 a=cuts(a,h)
 # Recesses face the interior. Clearance for tool and M3 button heads.
 for x in (q[0]-7.5,q[0]+7.5):
  for z in (ZB-8,ZB+8):
   dr=(0,-1 if rear else 1,0)
   a=a.cut(cq.Solid.makeCylinder(1.7,10,(x,q[1]-dr[1],z),dr),cq.Solid.makeCylinder(3.2,29,(x,q[1]+dr[1]*7,z),dr))
 return one(a)
def spider():
 # One 9 mm aluminium spider, pockets for the bed spacers, 3 radial beam seats.
 bodies=[];holes=[];inner=[]
 for i,(p,d) in enumerate(zip(P,D)):
  lo,hi=ENDS[i];z=31
  bodies.append(at(rounded(lo-2,hi+2,-8,8,z,40,2),p,d))
  inner.append(p+(lo+6)*d)
  u=np.array(MOUNTS[i])
  bodies.extend([disk(u,10,z,40),bar(u,p-9*d,17,z,40)])
  # bosses can be machined as part of the spider or separate turned spacers
  holes.append(disk(u,1.5,33,41))
  for dist in railholes(i):holes.append(disk(p+d*dist,1.5,30,37))
 for a,b in zip(inner,inner[1:]+inner[:1]):bodies.append(bar(a,b,13,31,40))
 return cuts(one(bodies[0].fuse(*bodies[1:])),holes)
def pad(i):
 p=MOUNTS[i];return one(disk(p,5,40,BED).cut(disk(p,1.75,39,50)))
def pin(x,y,seat,run,r=2.7,head=1.6):
 # run positive extends up
 end=seat+run
 shank=tube(x,y,min(end,seat),max(end,seat),1.5)
 top=seat-np.sign(run)*head
 body=tube(x,y,min(top,seat),max(top,seat),r)
 key=cq.Workplane('XY',origin=(x,y,top)).polygon(6,2.31).extrude(np.sign(run)*1.05).val()
 return one(shank.fuse(body).cut(key))
def studparts():
 yield studyname('Ball stud and plate'),stud(),'gold'
 yield 'MGN9C block envelope',block(),'slate'
 for x in [-5,5]:
  for y in [-7.5,7.5]:yield 'Block screw',pin(x,y,17,6.8),'dark'
def studyname(s):return s
def carriage(i):
 yield 'Aluminium arm',lower(i),'navy'
 for j,s in enumerate(cap()):yield 'Split keeper '+str(j+1),at(s,P[i]),'teal'
 for x,y in capXY+P[i]:yield 'Keeper screw',pin(x,y,2.35,-10,2.75,3.),'steel'
 for j in range(27,37):
  f=ref(16+37*i+j)
  yield ('T8 brass nut' if j==[27,36,36][i] else 'Z guide block'),move(f,(0,0,ZB-36.35)),'gold' if j==[27,36,36][i] else 'slate'
 # T8 and MGN9H hardware
 low=ZB-(19.95 if i==2 else 15.95)
 for x,y in NUT[i]+8.1315*unit([0,90,180,270]):yield 'Nut screw',pin(x,y,low-4,10),'dark'
 for x in [-7.5,7.5]:
  for z in [ZB-8,ZB+8]:
   f=pin(x,0,7,-9.8)
   yield 'Z block screw',move(f.rotate((0,0,0),(1,0,0),90 if i==2 else -90),(*BLOC[i],z)),'steel'
def platform():
 for j in range(10):
  yield ['Spring sheet','Bed screw','Magnetic sheet','Ground screw','Thermal fuse','MIC6 bed','Bed screw','Fuse screw','Bed screw','Heater'][j],move(ref(j),(0,0,BED-37.1)),{0:'slate',5:'alu',9:'rust',4:'rust'}.get(j,'dark')
 yield 'Triangular carrier',spider(),'teal'
 for i,(p,d) in enumerate(zip(P,D)):
  yield 'Standoff '+LABELS[i],pad(i),'gold'
  yield 'Guide '+LABELS[i],at(rail(i),p,d),'steel'
  for x in railholes(i):yield 'Rail screw',at(pin(x,0,28,8,2.75,3),p,d),'dark'
if __name__=='__main__':
 import pickle
 groups=[list(platform())]+[list(carriage(i)) for i in range(3)]+[list(studparts())]
 for j,l in enumerate(groups):
  for i,(label,g,c) in enumerate(l):
   if not g.isValid():print('invalid',j,i,label)
   if i<2 or g.Volume()>4500:print(j,i,label,round(g.Volume()),bbox(g))
   for n,(s,t,_) in enumerate(l[:i]):
    if j==0 and i<10 or j!=0 and j!=4 and 7<=i<17 and 7<=n<17:continue
    u,v=bbox(g),bbox(t)
    if (u[3:]<=v[:3]+.0001).any() or (v[3:]<=u[:3]+.0001).any():continue
    v=g.intersect(t).Volume()
    if v>0.001: print('intersect',label,s,i,n,round(v,2),flush=True)
 for j,l in enumerate(groups):
  for i,(label,g,c) in enumerate(l):g.exportBrep('cache/g%d-%d.brep'%(j,i))
 import json
 json.dump([[(n,c) for n,g,c in l] for l in groups],open('cache/list.json','w'))
