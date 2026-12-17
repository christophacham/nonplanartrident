"""Trident R2 five-position lift, in mm. Add BASE in R2 coordinates.
frame() and lines() use lift-local axes. moving() uses the centre dock tip as origin.
"""
from pathlib import Path
import math,sys, numpy as np, pickle, csv
from functools import lru_cache
work=Path(__file__).resolve().parent
src=work.parent/'.alps-lift'
sys.path.insert(0,str(src))
from geom import Group,box,cq,tm,black,dark,gray,steel,silver,red,wine,gold,teal,copper,wire,white,tips,Z,Y
import tethers
out=work.parent/'outputs/R2 250/ALPS rack'
BASE=(-195,0,Z)
R=20/math.pi # 20 teeth x 2 mm
YAX=55.
A=94.
B=326.
stroke=198.
def cy(x,y,z,r,d):return cq.Solid.makeCylinder(r,d,(x,y,z),(0,1,0))
def cx(x,y,z,r,d):return cq.Solid.makeCylinder(r,d,(x,y,z),(1,0,0))
def cz(x,y,z,r,d):return cq.Solid.makeCylinder(r,d,(x,y,z))
def tube(x,y,z,r,R,d):return cx(x,y,z,R,d).cut(cx(x-1,y,z,r,d+2))
def hexY(x,y,z,r,h):return cq.Workplane('XZ',origin=(x,y,z)).polygon(6,r*2).extrude(-h).val()
def capY(x,y,z,r,d,back=False):
 if back:return cy(x,y,z,r,d).cut(hexY(x,y+.45*d,z,r*.54,d))
 return cy(x,y,z,r,d).cut(hexY(x,y-.1,z,r*.54,d*.6))
def capX(x,y,z,r,d):
 return cx(x,y,z,r,d).cut(cq.Workplane('YZ',origin=(x-.1,y,z)).polygon(6,r*1.03).extrude(d*.6).val())
def mirror(g):
 a=Group()
 for n,c,s in g.cad:a.put(n,c,s.mirror('YZ'))
 return a
def sides(g,a):
 g.attach(a,prefix='Right ');g.attach(mirror(a),prefix='Left ')
def put(g,n,c,s):g.put(n,c,s.clean())
def boxz(p,d,r=0):return box(p,d,r,'Z')
def boxx(p,d,r=0):return box(p,d,r,'X')
def boxy(p,d,r=0):return box(p,d,r,'Y')
def nonsync(g):return [t for t in g if 'Belt loop' not in t[0]]
@lru_cache(None)
def tower():
 a=Group()
 # The R2 slot lies at X195 on the Y10 face. Bridge feet stay below the top frame corner.
 foot=boxy((193.5,19.5,132),(20,19,74),3)
 mast=boxz((188,35.5,251),(13,13,330),1.25)
 # Clear the full 2020 side extrusion. The step forms a registration land
 # alongside the existing side member, backed by the unbroken guide rail.
 mast=mast.cut(box((193.3,35.5,185.45),(17.6,16,23.6),1.55,'Y'))
 mast=mast.fuse(boxz((183.,25.85,185.45),(3,7.5,31.),.52))
 for z in (313,339):mast=mast.cut(cx(191,42,z,3.12,5))
 for z in (106,155):
  foot=foot.cut(cy(195,9,z,2.8,25)).cut(cy(195,24,z,4.8,6))
  mast=mast.cut(cy(195,28,z,4.9,18))
  a.put('M5 slot socket cap',steel,capY(195,24,z,4.4,4.7,True))
  a.Y('M5 into existing post slot',steel,195,4.2,z,2.37,19.8)
 for z in (115,145):
  mast=mast.cut(cy(187.5,28,z,1.72,16)).cut(cy(187.5,38.8,z,3.14,4))
  foot=foot.cut(cy(187.5,21,z,1.5,9))
  a.put('Mast fixing',steel,capY(187.5,38.8,z,2.75,3,True))
  a.Y('Mast fixing shaft',steel,187.5,21.5,z,1.43,17.3)
 put(a,'R2 post adapter',red,foot)
 rail=boxz((178.75,34,202),(5.5,9,232),.42)
 for z in [124,164,204,244,284,310]:
  rail=rail.cut(cx(175,34,z,1.69,8)).cut(cx(175,34,z,2.95,4.0))
  mast=mast.cut(cx(181,34,z,1.53,7))
  a.put('Guide screw head',gray,capX(176.2,34,z,2.7,2.8))
  a.pin('Guide screw shank',steel,(179,34,z),(187,34,z),1.4)
 for z in [A,B]:
  # Pulley on the inboard end, bearing on a bracket integral with the mast.
  seat=boxx((188,50.75,z),(12.5,17.5,17.5),2.7).fuse(boxx((188,55,z),(12.5,17,17.5),3))
  seat=seat.cut(cx(181,55,z,6.6,15))
  mast=mast.fuse(seat)
  a.put('Shaft bush',silver,tube(181.76,55,z,3.09,6.55,12.45))
  if z==A:
   a.pin('Idler spindle',steel,(167.1,55,z),(195.5,55,z),3)
   a.put('Idler retainer',dark,capX(166.05,55,z,4,1.05))
  a.put('20T pulley rim',gold,tube(168.2,55,z,3.02,R-.68,6.6))
  for x in (167.3,174.8):a.put('Belt keeper',steel,tube(x,55,z,3.02,7.83,.9))
  a.put('Pulley hub',gold,tube(175.7,55,z,3.02,5.12,5.7))
 put(a,'Outboard mast and journals',dark,mast)
 put(a,'9 mm linear guide',steel,rail)
 # Closed GT2 pitch line 504 mm, 6 wide. Tooth detail omitted.
 def capsule(r):
  return box((171.5,YAX,(A+B)*.5),(6,r*2,B-A)).fuse(cx(168.5,YAX,A,r,6),cx(168.5,YAX,B,r,6)).clean()
 put(a,'Belt loop 504-2M-6',black,capsule(R+.68).cut(capsule(R-.68)))
 # Positive stop lands against shoe on the low datum. Index sensors sense runner flag.
 stop=boxz((176.25,24.1,85.65),(15,7.8,3.3),1).fuse(boxz((183.05,28.45,85.65),(2.4,1.1,3.3),.25))
 put(a,'Lower stop',wine,stop)
 for z in (103,301):
  a.cube('Height switch mount',gray,(182.5,24,z),(2,10,11),.6,'Y')
  a.cube('Lift proximity pickup',teal,(179.9,21,z),(3.2,4.5,7),.65,'Y')
 # Cap supported on mast, indexed to previous overhead comb.
 arm=boxx((182.75,77.5,421.5),(15.5,113,11),1.35)
 arm=arm.fuse(boxx((177.25,125,421.5),(6.5,20,11),1.25))
 arm=arm.fuse(boxz((188,35.5,421.5),(13,13,11),1.25))
 for v in (33,38):
  arm=arm.cut(cz(188,v,415,1.4,15))
  a.Z('Comb bracket screw',steel,188,v,427,2.08,1.9)
 put(a,'Comb outrigger',dark,arm)
 return a
@lru_cache(None)
def frame(variant='Lift'):
 a=Group()
 sides(a,tower())
 a.pin('Common shaft 6 mm',steel,(-197,55,B),(199,55,B),3)
 a.put('Circlip',gray,tube(-196.6,55,B,3.02,4.9,1.9))
 flange=boxx((196.625,55,B),(4.25,37,37),3.6).cut(cx(193,55,B,4,9))
 for u in (-13,13):
  for v in (-13,13):
   flange=flange.cut(cx(193,55+u,B+v,1.7,7))
   a.put('Motor fixing',steel,capX(191.7,55+u,B+v,2.7,2.8))
 a.put('Motor flange',red,flange)
 a.put('Brake motor envelope',black,boxx((217.75,55,B),(38,35.2,35.2),3.4).cut(cx(198,55,B,3.06,8)))
 a.pin('Holding brake envelope',gray,(236.75,55,B),(248,55,B),13.5)
 comb=box((0,125,420),(348,19,8),1.7,'X')
 for i,x in enumerate(tips):
  for u,v,r in [(x,125,3.85),(x+9,126,4.38)]:
   comb=comb.cut(cz(u,v,414,r,12))
   a.put('T%d sliding eye'%i,teal if u==x else gold,cz(u,v,415,r-.1,10).cut(cz(u,v,414,r-1.2,12)))
 a.put('Five lane overhead comb',gray,comb)
 return a

@lru_cache(None)
def shoe():
 a=Group()
 # Carriage has a clearance channel around guide and wraps the crossbar end.
 b=boxx((173.55,34,103),(15.1,20,31.4),1.7)
 b=b.cut(boxz((181.35,34,103),(11.1,9.5,40),.45))
 b=b.fuse(boxx((171,20,98),(10,9,20),1.2))
 b=b.fuse(boxy((161.8,18,98),(9.6,5.,20),1.5)).fuse(boxy((164,18,98),(8,5,20),1.3))
 # Front ear goes ahead of the bar face.
 b=b.cut(boxz((158,20,94.5),(16,14,27)))
 b=b.fuse(boxy((166,18.8,98),(1,6.6,16),.35))
 # Bridge lip behind bar, two longitudinal fasteners.
 b=b.fuse(boxy((163.75,32.6,96),(10.5,5.2,18),1.8))
 for z in (91,101):
  b=b.cut(cy(162,29,z,1.52,8))
  a.Y('End lug screw',steel,162,14,z,1.44,20.5)
  a.put('End lug socket',steel,capY(162,11.5,z,2.65,2.5))
 put(a,'Wraparound slider',red,b)
 # Lower clamp center clears the idler at Z94. Return run passes behind clamp.
 y0=55-R
 a.cube('Belt jaw',gray,(171.5,(44+y0-.68)/2,110),(10,y0-.68-44,13),.48,'X')
 a.cube('Belt pressure plate',steel,(171.5,y0+1.88,110),(10,2.4,13),.42,'X')
 for x in (167.56,175.44):
  for z in (107,113):
   a.put('Clamp fastener',gold,capY(x,y0+3.08,z,1.68,1.25,True))
 a.cube('Index flag',steel,(176.9,21.5,103),(1.8,5,8),.7,'Y')
 return a

@lru_cache(None)
def dock():
 a=Group()
 # All local to a parked tool. Stud heads approach from +Y, seat on Z94.05.
 wall=boxy((0,-30.45,95),(33,7.1,26),2.5)
 for x in (-10,10):
  boss=boxy((x,-24.05,97),(10.5,6.1,11),1.7)
  # Pocket for magnet, U seat for 5.9 head ending in open lead-in
  boss=boss.cut(cy(x,-24.2,97,3.05,5.2))
  nose=boxy((x,-18.35,97.55),(10.5,5.5,10.7),1)
  slot=boxy((x,-18.35,98.05),(6.5,7.2,8.0),1.85)
  # floor is a hard seat. The head slides freely on the withdrawal path.
  nose=nose.cut(slot)
  boss=boss.fuse(nose)
  # Maintain pocket clearance through root where nose starts.
  boss=boss.cut(slot).cut(cy(x,-24.2,97,3.05,3.21))
  wall=wall.fuse(boss)
  a.Y('Flush retention magnet',steel,x,-24.19,97,3,3.18)
  wall=wall.cut(cy(x,-35,87.6,1.5,8))
  a.Y('Station socket shank',steel,x,-50.45,87.6,1.43,22.55)
  a.put('Station cap',steel,capY(x,-52.25,87.6,2.6,1.8))
  wall=wall.cut(cy(x,-35,103,1.5,8))
  a.Y('Station socket shank',steel,x,-50.45,103,1.43,22.55)
  a.put('Station cap',steel,capY(x,-52.25,103,2.6,1.8))
 wall=wall.fuse(boxy((0,-24.3,97),(6,5.4,9),1))
 a.cube('Presence sensor reserve',teal,(0,-20.9,97),(5,1.4,6),.5)
 for j in [-1,1]:
  arm=boxy((j*13.6,-36.55,39.8),(4.2,6.7,88),1.4)
  # Limit rocking on the two studs with a narrow land alongside the fan.
  arm=arm.fuse(boxy((j*13.05,-31.35,48.5),(2,4.1,6.5),.68))
  wall=wall.fuse(arm)
 tie=boxz((0,-36.4,-2.5),(31.4,7,4.6),1.6)
 rail=boxz((0,-12.4,-4.65),(14.4,54.8,3.2),1.55)
 rail=rail.fuse(boxz((0,-28.4,-2.9),(10,10,4),1.6))
 wall=wall.fuse(tie).fuse(rail)
 # Crossbar seats in this open recess.
 wall=wall.cut(boxz((0,-42.5,96),(40,17,24)))
 put(a,'Magnet cradle and open air bridge',gray,wall)
 a.cube('Replaceable drip plate',copper,(0,-2,-2.53),(13,16,1.04),1.1,'Z')
 a.cube('Wipe insert',black,(0,10,-2.35),(13.2,7,1.4),.85,'Z')
 for y in (9,11):a.cube('Flexible wipe',teal,(0,y,-.70),(11,.7,1.90),.22,'Z')
 return a

@lru_cache(None)
def moving(variant='Lift'):
 a=Group()
 beam=boxx((0,-42,95),(331,16,22),1.7)
 for x in (-162,162):
  for z in (91,101):beam=beam.cut(cy(x,-51,z,1.7,19))
 for i,x in enumerate(tips):
  panel=boxy((x,-51,95.3),(31,2.,21.4),2)
  for xx in (x-10,x+10):
   for z in (87.6,103):
    panel=panel.cut(cy(xx,-53,z,1.67,5)).cut(cy(xx,-53,z,2.86,2.55))
    beam=beam.cut(cy(xx,-51,z,1.68,18))
  a.attach(dock(),(x,0,0),prefix='T%d '%i)
  a.put('T%d faceplate'%i,red,panel)
  for j in range(i+1):
   a.cube('T%d position mark'%i,silver,(x+(j-i*.5)*3.3,-52.175,95.3),(1.66,.35,7.25),.72)
 a.put('Crossbeam',black,beam)
 brackets=Group()
 sides(brackets,shoe())
 a.attach(brackets,(0,-64,0))
 return a

def routes(working=True,y_active=168.):
 for i,x in enumerate(tips):
  active=bool(working and i==2)
  p=tethers._points(i,x,y_active if active else 64.,0. if active or not working else 198.,active,.5)
  for j,(name,c,r) in enumerate([('PTFE',teal,2.05),('Loom',wire,2.45)]):
   q=p+j*tethers.OFFSET
   # Keep the short tail vertical through the sliding eye.
   tail=q[-1]+np.array([0.,0.,10.])
   yield f'T{i} {name}',c,r,np.vstack((q,tail))

@lru_cache(None)
def lines(working=True,y_active=168.):
 a=Group()
 for n,c,r,q in routes(working,y_active):
  # These two states are planar curves, with constant X for each route.
  # Reconstruct tethers._shift with tangent lines and true circular arcs.
  # This avoids arbitrary spline oscillation at either straight lead.
  x,y,z=q[0];end=q[-1,1]
  delta=abs(end-y)
  sign=np.sign(end-y)
  if sign>0:
   rr=40.;first=z+23.;angle=math.acos(1-delta/(2*rr));span=2*rr*math.sin(angle)
  else:
   rr=120.;first=155.;span=260.
   angle=math.asin(2*rr/math.hypot(span,delta-2*rr))+math.atan2(delta-2*rr,span)
  def p(t,reverse=False):
   off=sign*rr*(1-math.cos(t));h=rr*math.sin(t)
   return cq.Vector(x,end-off,first+span-h) if reverse else cq.Vector(x,y+off,first+h)
  edges=[cq.Edge.makeLine(cq.Vector(*q[0]),p(0)),cq.Edge.makeThreePointArc(p(0),p(angle*.5),p(angle))]
  if (p(angle)-p(angle,True)).Length>1.e-5:edges.append(cq.Edge.makeLine(p(angle),p(angle,True)))
  edges.extend([cq.Edge.makeThreePointArc(p(angle,True),p(.5*angle,True),p(0,True)),cq.Edge.makeLine(p(0,True),cq.Vector(*q[-1]))])
  edge=cq.Wire.assembleEdges(edges)
  wp=cq.Workplane(cq.Plane(origin=edge.startPoint(),normal=edge.tangentAt(0))).circle(r)
  if n.endswith('PTFE'):wp=wp.circle(1.25)
  volume=wp.sweep(edge,isFrenet=False).val()
  if not volume.isValid(): raise ValueError(n)
  a.put(n,c,volume)
 return a

def newgroups(working,y_active=168.):
 return {'Frame and drive': (frame(),BASE), 'Rack with five docks': (moving(),(-195,64.,Z+(198. if working else 0))), 'Looms and PTFE': (lines(working,y_active),BASE)}
def export(a,title):
 p=out/(title+'.step')
 a.export(str(p))
 print('Saved',p,p.stat().st_size,flush=True)
 v=cq.importers.importStep(str(p)).val()
 print(len(v.Solids()),'reopened valid',v.isValid(),flush=True)
def aset(name,g):
 group=cq.Assembly(name=name)
 for i,(n,c,s) in enumerate(g.cad):
  assert s.isValid(),n
  group.add(s,name=f'{i:03d} {n}',color=cq.Color(*[j/255 for j in bytes.fromhex(c)]))
 return group
def main():
 for name,fn in [('frame',frame),('moving',moving),('working',lambda:lines(True)),('handoff',lambda:lines(False))]:
  g=fn();print(name,len(g),[(n,len(s.Solids())) for n,c,s in g.cad if len(s.Solids())!=1 or not s.isValid()],flush=True)
  with (work/(name+'.pkl')).open('wb') as f:pickle.dump(Group(g),f)
 for working in (True,False):
  name='Working' if working else 'Handoff'
  a=cq.Assembly(name='R2 ALPS '+name)
  for title,(g,loc) in newgroups(working).items():
   a.add(aset(title,g),loc=cq.Location(cq.Vector(*loc)))
  export(a,name+' - Lift and looms')
if __name__=='__main__':main()
