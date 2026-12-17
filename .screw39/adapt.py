from pathlib import Path
p=Path('model.py');s=Path('original.py').read_text().replace('nx=33.56','''nx=33.56
cy=27.20
top=102.60
pilot_dia=3.65
guide_dia=3.20''')
s=s.replace('A socket accepts the 3 mm steel pin from below.','An axial M3 insert drives the screw through a lower guide.')
s=s.replace('nose=box((28.3,14.08,95.050),(37.45,30.1,102.1),1.7,\'|Z\')','nose=box((28.3,14.08,95.05),(37.45,30.20,top),2.75,\'|Z\')').replace("nose=cham(nose,.28,'>Z')","nose=cham(nose,.18,'<Z')").replace(' p=p.cut(cyl((nx,27.45,94),Z,1.54,6.72))','')
a=s.index(' # Axially accessible');b=s.index('def shoulder(')
s=s[:a]+''' # Flat button seat, open driver access and guide. No side port.
 p=p.cut(cyl((nx,cy,top),Z,3.48,29.))
 depth=4.45 if pilot else 4.003
 seat_radius=pilot_dia/2 if pilot else 2.002
 p=p.cut(cyl((nx,cy,top-depth),Z,seat_radius,depth+.5))
 return p.cut(cyl((nx,cy,94),Z,guide_dia/2,6)).clean()
def slim_insert():
 # Simplified Ø4 x 4 M3 heat set, installed envelope.
 a=tube((nx,cy,top-4),Z,2.,1.505,4.)
 for z in (top-3.98,top-2.23,top-.33):
  a=a.cut(tube((nx,cy,z),Z,2.1,1.78,.31))
 return a.clean()
def button():
 # Nominal M3 major diameter including 0.2 mm end lead, integral button with a 2 mm AF socket.
 w=cq.Workplane("XZ").moveTo(0.,-20.).lineTo(1.3,-20.).lineTo(1.5,-19.8).lineTo(1.5,0.).lineTo(2.85,0.).lineTo(2.85,.17)
 w=w.threePointArc((2.36,1.14),(1.40,1.65)).lineTo(0,1.65).close()
 a=w.revolve(360,(0,0),(0,1)).val()
 q=xy([(2/sqrt(3)*cos(j*pi/3),2/sqrt(3)*sin(j*pi/3)) for j in range(6)],.61,2)
 return a.cut(q).clean().translate((nx,cy,top))
''' +s[b:]
a=s.index('def rod(');b=s.index('@lru_cache(None)\ndef bodies',a)
s=s[:a]+s[b:]
s=s.replace("('contact pin',guide(nx,27.45,82.6,18),steel)","('contact screw',button(),'A3C3C8')").replace(",('pin clamp',rod(),gray)",'').replace("('M2 clamp insert',inst2(nx,17.95,98.55),brass)","('slim M3 insert',slim_insert(),brass)")
p.write_text(s)
p=Path('scene39.py');s=p.read_text().replace("'contact pin':'1BAA9E'","'contact screw':'1BAA9E'").replace("'contact pin':'Pin 3 x 18'","'contact screw':'M3 x 20 button screw - major diameter'").replace("'pin clamp':'M2 x 8 clamp'","'slim M3 insert':'M3 insert - 4 OD x 4'").replace('Long guide slide and contact pad','M3 slide - axial guide');p.write_text(s)
p=Path('proto.py');s=p.read_text().replace('39 Crossbow - passive prototype','39C Crossbow - M3 screw alternative')
s=s[:s.index('def fit()')]+'''def fit():
 # Identical transverse build direction and 7.55 mm stack, dots mark increasing bore sizes.
 a=box((0,0,0),(36,9,7.55),1.6,'|Z')
 for j,d in enumerate([3.55,3.65,3.75]):
  x=6+12*j
  a=a.cut(cyl((x,6,-.1),Z,guide_dia/2,4),cyl((x,6,3.1),Z,d/2,5))
  for i in range(j+1):
   a=a.cut(cyl((x+(i-j/2)*1.8,1.55,6.62),Z,.53,2))
 return a.clean()
if __name__=='__main__':
 orient(carriage(True),'01 M3 contact slide - slim pilot',X,90)
 orient(fit(),'02 M3 test strip - smallest to largest',X,90)
''';p.write_text(s)
p=Path('test.py');s=p.read_text().replace("k!='contact pin'","k!='contact screw'").replace("check('engage'",'''# New Y datum. Re-solve the nominal lever contact at each angle.
def recalc(k):
 rot=T(delta)@S.rot(k)@T(-delta)
 arm.set_transform('lever',rot)
 lo=0;hi=14
 for it in range(18):
  y=(lo+hi)/2
  if arm.in_collision_single(L,transform=T([0,-y,0])):hi=y
  else:lo=y
 return lo
# Same major-diameter cylinder where it contacts the lever. Verify with bisection.
for row in ph:row[1]=recalc(row[0])
print('contact',ph[0],ph[-1],flush=True)
check('engage' ''').replace('[(0,.5),(0,1)]','[(0,.25),(0,.75)]')
s=s.replace('Pin clearance','Screw clearance').replace('Pin neighbour','Screw neighbour')
p.write_text(s)
