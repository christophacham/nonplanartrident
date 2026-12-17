from parts import *
def strip(pts,y0,y1):
 return cq.Workplane('XZ').polyline(pts).close().extrude(y1-y0).val().translate((0,y1,0))
def profile(w):
 # Width along Y. Radius at the transition to the clip seat.
 x=cq.Workplane('XZ').moveTo(-59,24).lineTo(-47,24).lineTo(-38.5,17).lineTo(-28.70,-3.35).radiusArc((-25.0,-5.55),-4.20).lineTo(90,-5.55).lineTo(90,-17.25).lineTo(29,-31.55).lineTo(-27,-31.55).radiusArc((-36,-26),10.5).lineTo(-52.5,9.4).lineTo(-59,10.8).close()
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
 if k==2:
  a=org.cut(box(-55.,110,-50,50,-40,80))
  s=profile(30.)
  # Twin load paths clear the nut flange and the block screw heads.
  sides=strip([(-91,16.9),(-91,51),(-84,51),(-53,31),(-39,16),(-45,10),(-52,10),(-79,10),(-88,13)],-15.5,15.5)
  sides=sides.cut(box(-98,-59.7,-11.95,11.95,-8,66))
  g=holes(s.fuse(sides))
 else:
  # Keep access to the off-centre flange, the tapped holes and counterbores.
  a=org.cut(box(-43.,110,-50,50,-40,80))
  s=profile(30.).cut(box(-101,-43.6,-50,50,-50,80))
  inner=strip([(-69,19),(-65,24),(-59,27.4),(-49,29.6),(-39,16),(-41,-4),(-55,8),(-64,9)],5.8,17.6)
  inner=inner.cut(tube(-51.42,7.5,-33,45,3.55)).cut(tube(-57.39,13.69,-33,45,5.1))
  outer=strip([(-69,21),(-67,35),(-63,36),(-48,29.2),(-39,15),(-40,-3),(-48,6),(-62,11)],-22.2,-18.8)
  haunch=strip([(-53,10),(-47,24),(-38,16),(-32,-4),(-35,-13),(-45,-6)],-22.2,-10)
  outer=outer.fuse(haunch).cut(tube(-57.512,-6.808,-32,40,12.25))
  # trim to the front motor envelope, 0.6 mm nominal relief
  motor=box(-184.85,-141.15,-145.65,-101.50,-40,-11.2).translate((120,85,0)).rotate((0,0,0),(0,0,1),-TH[0])
  if k==1:inner=inner.mirror('XZ');outer=outer.mirror('XZ');motor=motor.mirror('XZ')
  g=holes(s.fuse(inner,outer)).cut(motor)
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
