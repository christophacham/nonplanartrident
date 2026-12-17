from parts import *
def strip(pts,y0,y1):
 return cq.Workplane('XZ').polyline(pts).close().extrude(y1-y0).val().translate((0,y1,0))
def profile(w):
 # Width along Y. Radius at the transition to the clip seat.
 x=cq.Workplane('XZ').moveTo(-59,24).lineTo(-47,24).lineTo(-38.5,17).lineTo(-28.10,-3.35).radiusArc((-24.5,-5.55),-4.05).lineTo(90,-5.55).lineTo(90,-17.25).lineTo(29,-31.55).lineTo(-27,-31.55).radiusArc((-36,-26),10.5).lineTo(-52.5,9.4).lineTo(-59,10.8).close()
 return x.extrude(w/2,both=True).val()
def holes(s):
 for x,y in ENDHOLES:
  s=s.cut(tube(x,y,ZPAD-6.8,ZPAD+1,2.05))
 s=s.cut(box(-23.35,87.35,-3.72,3.72,-6.95,2))
 for y in [-5,5]:s=s.cut(along(-23.35,87.35,y,ZROD+.05,1.55))
 # magnet tunnel plus slip-in captive spacer and 3 mm cross pin
 s=s.cut(box(-19.5,93,-5.35,5.35,-12.05,-8.65))
 s=s.cut(cq.Solid.makeCylinder(1.65,40,(79,-20,-10.35),(0,1,0)))
 return s
def new(k=2):
 org=old(k)
 if k!=2:raise NotImplementedError
 # Replace the cantilever, retaining the rear rail interface
 a=org.cut(box(-55.,110,-50,50,-40,80))
 s=profile(30.)
 sides=strip([(-84,16.8),(-74,21.6),(-65,25),(-47,24),(-51.7,11.8),(-59,10.8),(-79,11.8),(-84,14)],-15,15)
 sides=sides.cut(box(-88,-58.8,-11.7,11.7,-8,40))
 # keep nut/fasteners and rail access free
 g=holes(s.fuse(sides))
 res=one(a.fuse(g))
 return res
def spacer():
 s=box(61.1,77.3,-5.05,5.05,-11.85,-8.85)
 return s
if __name__=='__main__':
 import sys
 for arg in sys.argv[1:]:
  k=int(arg);n=new(k)
  print('valid',n.isValid(),n.Volume(),bbox(n))
  cq.exporters.export(n,'C'+arg+'.step')
  cq.exporters.export(spacer(),'Spacer.step')
