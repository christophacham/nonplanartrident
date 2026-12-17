from pathlib import Path
p=Path('../.working-servo/mechanism.py')
s=p.read_text().replace("'.working-servo'","'.working-twin14'").replace("'outputs/R2 250/Servo cutter dock'","'outputs/R2 250/Twin guide screw dock'").replace('def bolt(', 'def screw(').replace('bolt((', 'screw((')
s=s.replace('def chassis():','def chassis(pilot=False):')
s=s.replace('25.48,133.4),(21.1,140.45),(11.4,140.45),(5.3,143.3)','25.48,139.6),(20.6,147.15),(11.4,147.15),(5.3,150.3)').replace('21,131.3','21,129.6').replace('21.,131.3','21.,129.6')
s=s.replace('96.3),(20.6,12,101.7)','95.8),(20.6,12,99.8)')
i=s.index(' for h in [84.9,146.4]:')
j=s.index(' # Two tie slots',i)
s=s[:i]+''' # A common 2 mm key for the frame, clamp and shoulder screws.
 for h in [84.9,146.4]:
  g=g.cut(cyl((-1,0,h),X,1.73,12),cyl((5.00,0,h),X,3.35,6))
 # Shoulder screws sit on the two lower heat-set inserts. Both heads have 0.2 mm axial relief.
 bore=2.2 if pilot else 2.501
 for yy in guideY:
  g=g.cut(cyl((guideX,yy,125),Z,2.125,9),cyl((guideX,yy,90.46 if pilot else 90.799),Z,bore,5.0),cyl((guideX,yy,88),Z,1.72,6))
 # Two integral pilots index the servo ears. Washers bridge the flange and ear instead of drilling the servo.
 for z in (109.5,137.3):
  g=g.fuse(cham(cyl((shaftX,3.45,z),Y,1.10,1.80),.23,'<Y'))
 for z in (104.25,142.55):
  pad=box((11.35,2.68,z-2.34),(19.75,5.5,z+2.34),.65,'|Y')
  # 2.9 mm edge distance to the servo ear. The pad is full-width around the insert and relieved at the ear.
  zz=(100.2,106.84) if z<120 else (139.96,146.60)
  pad=box((11.35,2.68,zz[0]),(19.75,5.55,zz[1]),.50,'|Y')
  g=g.fuse(pad)
  g=g.cut(cyl((shaftX,2.0,z),Y,bore,5.15 if pilot else 4.681),cyl((shaftX,2.0,z),Y,1.685,10))
''' +s[j:]
s=s.replace('Z,2.515,12','Z,3.015,12')
i=s.index('@lru_cache(None)\ndef fixed():')
j=s.index('def deg(',i)
s=s[:i]+'''def shoulder(y):
 # Accu SSH-M3-35-4-A4 smooth shoulder screw. Nominal threads represented as cylinders.
 h=94.8
 screw=cyl((guideX,y,h-4),Z,1.49,4.08).fuse(cyl((guideX,y,h),Z,2.0,35.04))
 head=cham(cyl((guideX,y,h+35),Z,3,3),.145,'>Z')
 key=xy([(guideX+1.1547*cos(j*pi/3),y+1.1547*sin(j*pi/3)) for j in range(6)],h+36.25,3)
 return screw.fuse(head).clean().cut(key)
def nut(h):
 # 6 mm slot, the bearing lip is 2 mm below the frame face. Simplified roll-in profile.
 p=[(-2,-4.88),(-2.78,-4.88),(-5.6,-2.06),(-5.6,2.06),(-2.78,4.88),(-2,4.88)]
 z=xy(p,h-5.1,10.2)
 return cham(z,.24,'not |Z').cut(cyl((-6,0,h),X,1.51,5))
def insert(x,y,z,vertical):
 q=tube((0,0,0),Z,2.50,1.51,4)
 for a,h in [(0,.28),(1.73,.54),(3.72,.28)]:
  q=q.cut(tube((0,0,a-.001),Z,2.7,2.15,h+.002))
 if not vertical:q=q.rotate((0,0,0),X,-90)
 return q.translate((x,y,z))
@lru_cache(None)
def fixed():
 g=[('Upright mount - installed seats',chassis(),graph),('MG90S servo envelope',motor(),black)]
 for i,h in enumerate([84.9,146.4]):
  g.append((['Lower','Upper'][i]+' M3 x 10 post screw',screw((5.,0,h),X,1.49,10,2.85,1.65,1.155),steel))
 for i,z in enumerate([104.25,142.55]):
  g.append((['Lower','Upper'][i]+' M3 x 6 ear clamp',screw((shaftX,1.82,z),(0,-1,0),1.49,6,2.85,1.65,1.155),steel))
 g.append(('Output spline reference',tube((shaftX,-6.99,shaftZ),Y,2.38,.94,2.19),brass))
 g.append(('Horn screw',screw((shaftX,-7.65,shaftZ),(0,-1,0),.90,2.77,1.95,1.35,.77),gray))
 for i,y in enumerate(guideY):g.append(('M3 shoulder screw D4 x 35 '+str(i+1),shoulder(y),steel))
 return g
@lru_cache(None)
def hardware():
 g=[]
 for i,z in enumerate([84.9,146.4]):g.append(('M3 2020 T-nut '+str(i+1),nut(z),gray))
 for i,z in enumerate([104.25,142.55]):g.append(('M3 x 9 x 0.8 washer '+str(i+1),tube((shaftX,1.82,z),Y,4.5,1.60,.8),gray))
 for i,z in enumerate([104.25,142.55]):g.append(('M3 heat insert - servo '+str(i+1),insert(shaftX,2.68,z,False),brass))
 for i,y in enumerate(guideY):g.append(('M3 heat insert - guide '+str(i+1),insert(guideX,y,90.8,True),brass))
 return g
''' +s[j:]
s=s.replace('Bush 3 x 5 x 8','Bush 4 x 6 x 8').replace('Z,2.5,1.535,8','Z,3.0,2.04,8')
s=s.replace(' return v\ndef test(lift):',' return v+hardware()\ndef test(lift):')
s=s.replace('  pad=box((11.35,2.68,z-2.34),(19.75,5.5,z+2.34),.65,\'|Y\')\n','')
Path('mechanism.py').write_text(s)
