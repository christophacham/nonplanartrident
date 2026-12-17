from pathlib import Path
def load(n):return Path('oldTrial/'+n+'.py').read_text()
def save(n,v):Path(n+'.py').write_text(v)
s=load('model').replace('blank,capsule2,axes,meshgroup','blank,capsule2,meshgroup').replace('nx=33.56','nx=33.95').replace('cy=27.20','cy=26.70').replace('pilot_dia=3.65','pilot_dia=4.40').replace('spy=17.75','spy=18.75')
s=s.replace('6.,9.35,153','6.85,9.35,153').replace('5,0,h),X,3.35','6.7,0,h),X,3.35').replace('4.30 track with its far end relieved for the 4 mm shoulder','5.50 slot for the 5.20 printed journals').replace('3,9,2.15','3,9,2.75')
s=s.replace('p=seat(p,*hook,14.75,-1,pilot)','p=seat(p,*hook,14.75,-1,pilot)').replace('Flat button seat','Flat socket-head seat').replace('4.45 if pilot','4.53 if pilot').replace('pilot_dia/2 if pilot else 2.002','pilot_dia/2 if pilot else 2.502')
s=s[:s.index('def slim_insert')]+'''def cap_screw(p,axis,L):
 # DIN 912 M3 simplified thread crest and hex. +axis points out toward the head.
 shaft=cham(cyl((0,0,-L),Z,1.50,L+.06),.2,'<Z')
 head=fil(cyl((0,0,0),Z,2.75,3.),.23,'>Z')
 hole=xy([(2.5/sqrt(3)*cos(j*pi/3),2.5/sqrt(3)*sin(j*pi/3)) for j in range(6)],1.65,2.)
 a=shaft.fuse(head).cut(hole).clean()
 if axis==X:a=a.rotate((0,0,0),Y,90)
 if axis==Y:a=a.rotate((0,0,0),X,-90)
 if axis==(0,-1,0):a=a.rotate((0,0,0),X,90)
 return a.translate(p)
def contactScrew():return cap_screw((nx,cy,top),Z,20.)
def contactInsert():return insert(nx,cy,top-4,True)
def axes():
 return [(loc+' M3 x 12 post screw',cap_screw((6.7,0,z),X,12.),steel) for loc,z in [('Lower',84.9),('Upper',146.4)]]+[('M3 2020 T-nut '+str(i+1),nut(z),gray)for i,z in enumerate([84.9,146.4])]
def makein(x,z,y,dir):return insert(x,y if dir==1 else y-4,z,False)
def guideBush(x=0,z=0):
 # Print on the flange. Screw clamps onto the sleeve and insert, leaving the guide free.
 a=rc(x,z,1.75,3.60,2.0).fuse(rc(x,z,3.69,2.60,6.06)).clean()
 return a.cut(rc(x,z,1,1.625,10)).clean()
def spool(x=0,z=0,outside=False):
 # Two identical printed halves. Flat outer face down. The lips meet inside the spring eye.
 a=rc(x,z,14.75,3.15,3.60).fuse(rc(x,z,18.30,2.,.45)).clean().cut(rc(x,z,14.,1.60,6)).clean()
 return a.mirror('XZ',(0,18.75,0)) if outside else a
def anchorScrew(x,z):return cap_screw((x,22.75,z),Y,12)
@lru_cache(None)
def bodies():
 f=[('station',post(),gph)]+axes()+[('fixed spring insert M3',makein(*anchor,14.75,-1),brass),('spring stud',anchorScrew(*anchor),iron)]
 m=[('shuttle',carriage(),crim),('contact screw',contactScrew(),'A3C3C8'),
 ('moving stud',anchorScrew(*hook),iron),
 ('M3 nose insert',contactInsert(),brass),
 ('M3 spring insert',makein(*hook,14.75,-1),brass)]
 for i,(x,z) in enumerate(guides):
  m.extend([('guide '+str(i+1),cap_screw((x,1.75,z),(0,-1,0),12),gray),('M3 track insert '+str(i+1),makein(x,z,9.75,1),brass),('Printed guide bush '+str(i+1),guideBush(x,z),'82919B')])
 for i in range(2):
  f.append(('Printed top collar '+str(i+1),spool(*anchor,i==1),'909CA6'))
  m.append(('Printed lower collar '+str(i+1),spool(*hook,i==1),'909CA6'))
 return f,m,[]
''' + s[s.index("if __name__"):]
save('model',s)
s=load('scene39').replace('M3 x 20 button screw - major diameter','M3 x 20 SHCS contact screw').replace("'slim M3 insert':'M3 insert - 4 OD x 4'","'M3 nose insert':'M3x5x4 nose insert'").replace('Upper spring screw','M3 x 12 upper spring').replace('Lower spring screw','M3 x 12 lower spring').replace("'M3 slide - axial guide'","'Printed M3 slide - top entry'")
save('scene39',s)
s=load('proto').split('def fit():')[0]+'''def fit():
 # Keep the horizontal test bores in the same print orientation as the slide.
 a=box((0,0,0),(45,10,7.55),1.8,'|Z')
 for j,d in enumerate([4.30,4.40,4.50]):
  x=7.5+15*j
  a=a.cut(cyl((x,6.5,-.1),Z,guide_dia/2,4),cyl((x,6.5,3.02),Z,d/2,5))
  for i in range(j+1):
   a=a.cut(cyl((x+(i-j/2)*1.8,1.55,6.62),Z,.53,2))
 return a.clean()
def trackFit():
 a=box((0,0,0),(27,13,5.5),2.)
 slot=cq.Workplane('XY').moveTo(13.5,6.5).slot2D(21.5,5.5).extrude(7).val()
 return a.cut(slot).clean()
if __name__=='__main__':
 orient(post(True),'01 Frame guide',Y,-90)
 orient(carriage(True),'02 M3 slide',X,90)
 orient(guideBush(),'03 Flanged guide bush x2',X,90)
 orient(spool(),'04 Spring collar x4',X,90)
 orient(fit(),'05 M3 seat test strip',X,90)
 orient(trackFit(),'06 Slot gauge',Z,0)
'''
save('proto',s)
s=load('genkit');s=s[:s.index("r+=take(pr,'def inst2(")]+s[s.index("r+=take('start39'"):]
s=s[:s.index("r+='''def axes():")]+s[s.index("r+=take('model',"):]
s=s.replace("'nx=33.56'","'nx=33.95'").replace("('Red','02 M3 slide')","('Red','02 Slide'),('Graphite','03 Guide and bushings'),('Fine','Complete M3 alternative')")
save('genkit',s)
s=load('slicing');s=s[:s.index("if plate=='Fit':jobs")]+"""hardware=[(2,201,180),(2,221,180)]+[(3,201+20*i,202+18*j)for i in range(2)for j in range(2)]
if plate=='Fit':jobs=[(4,140,154),(5,190,154),(2,139,183),(3,174,183),(3,194,183)]
elif plate=='Red':jobs=[(1,160,155)]
elif plate=='Graphite':jobs=[(0,129,158)]+hardware
elif plate=='Fine':jobs=[(0,122,158),(1,207,117)]+hardware
""" +s[s.index('t=[]'):]
s=s.replace('if i in (0,1):','if i in (0,1,4):')
save('slicing',s)
s=load('clear').replace('2,z))','2.5,z))').replace('Z,2.85,1.65','Z,2.75,3.0').replace('(1.18,104.27)','(1.45,105.62)').replace('for n,g,c in sum(bodies(),[]) if','for n,g,c in sum(bodies(),[]) if n!="contact screw" and ').replace('button()','contactScrew()')
save('clear',s)
