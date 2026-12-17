from catalog20 import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm as u
from reportlab.lib.colors import HexColor as H
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
for tag,font in zip('RMB',['Regular','Medium','Bold']):pdfmetrics.registerFont(TTFont(tag,'/usr/share/fonts/noto/NotoSans-'+font+'.ttf'))
W,Y=297,210
file=dest/'DD20 - Bambu fit.pdf'
p=Canvas(str(file),pagesize=(W*u,Y*u),pageCompression=1)
p.setTitle('Bambu   /   Locating pilot and rear inserts   /   V20')
p.setAuthor('Nonplanar')
ink='#152e3c';sea='#08776d';mute='#486471';orange='#ae4827';bg='#f3f6f7';rule='#d1dcdf';ice='#e2f2ef'
def rect(x,y,w,h,c):
 p.setFillColor(H(c));p.rect(x*u,(Y-y-h)*u,w*u,h*u,stroke=0,fill=1)
def line(x,y,X,V,c=rule,w=.25,d=False):
 p.setStrokeColor(H(c));p.setLineWidth(w*u);p.setDash([1.35*u,.75*u] if d else []);p.line(x*u,(Y-y)*u,X*u,(Y-V)*u)
def t(x,y,s,fs=3.3,f='R',c=ink,align='left',limit=None):
 p.setFillColor(H(c));p.setFont(f,fs*u);wide=pdfmetrics.stringWidth(s,f,fs)
 if limit and wide>limit:print('over',s,wide,limit)
 getattr(p,{'left':'drawString','right':'drawRightString','center':'drawCentredString'}[align])(x*u,(Y-y)*u,s)
def img(k,name,cx,top,h):
 f='v20/draw/'+k+name+'.jpg';w=h*Image.open(f).width/Image.open(f).height
 p.drawImage(f,(cx-w/2)*u,(Y-top-h)*u,w*u,h*u)
def logo():
 for i,c in enumerate(['#14ab96','#158678','#1c685f','#204556']):
  a=p.beginPath();a.moveTo(14*u,(Y-13-i*3.5)*u);a.curveTo(18*u,(Y-13-i*3.5)*u,19.5*u,(Y-10-i*3.5)*u,23*u,(Y-10-i*3.5)*u);a.curveTo(26.5*u,(Y-10-i*3.5)*u,28*u,(Y-13-i*3.5)*u,32*u,(Y-13-i*3.5)*u)
  p.setLineCap(1);p.setLineWidth(1.2*u);p.setStrokeColor(H(c));p.drawPath(a)
 p.setLineCap(0)
logo();t(39,17,'Bambu    /    Upper mount fit',7.0,'B');t(39,24,'DownDraft 4010    •    Nozzle and mounting holes held at their original positions',3.2,'R',mute)
t(283,16,'NONPLANAR     /     V20',3.7,'B',sea,'right');t(283,24,'AXIAL SECTION     /     mm',3.0,'M',mute,'right');line(14,30,283,30,ink,.5)
def sec(i):
 h=cq.Workplane('XZ',obj=shape20(i)).section(0).val()
 mask=cq.Face.makePlane(9,9,(0,0,47),(0,1,0))
 return h.intersect(mask)
b=sec('bbody')
for j,i in enumerate(['stock42','v20/baseB']):
 x=14+j*138
 t(x,41,['V19    /    Original Dragon bore','V20    /    Recess around the pilot'][j],4.6,'B')
 m=sec(i)
 cx=x+65.5
 rect(x,46,131,75,bg)
 p.saveState();c=p.beginPath();c.rect(x*u,(Y-121)*u,131*u,75*u);p.clipPath(c,fill=0,stroke=0)
 def obj(s,color):
  for face in s.Faces():
   path=p.beginPath()
   for wire in face.Wires():
    points=wire.sample(0.001)[0]
    for n,v in enumerate(points):
     (path.lineTo if n else path.moveTo)((cx+v.x*15)*u,(Y-108+(v.z-45.50)*15)*u)
    path.close()
   p.setFillColor(H(color));p.drawPath(path,stroke=0,fill=1,fillMode=0)
 obj(m,'#344d60')
 if j:obj(sec('stock42').cut(m),'#85e7ce')
 obj(b,'#d1914a')
 if not j:obj(b.intersect(m),'#d53628')
 line(cx,46,cx,121,'#95a7ad',.22,True)
 for offset in [-1,1]:
  xx=cx+offset*2.25*15
  line(xx,53,xx-offset*17,53,'#d8e1e5',.35)
 t(cx,54.2,'Ø4.50',3.8,'B',ink,'center')
 t(cx,78,'Ø4.77',4.25,'B',ink,'center')
 t(cx,84,'pilot',3.0,'M',mute,'center')
 if j:
  t(x+116,76,'3.40',3.7,'B','#ffffff','center')
  for yy in [57,108]:line(x+108,yy,x+121,yy,'#ffffff',.25)
  line(x+116,57,x+116,70,'#ffffff',.25)
  line(x+116,80,x+116,108,'#ffffff',.25)
 p.restoreState()
 t(x,130,['0.135 mm radial interference','0.165 mm radial clearance'][j],4.45,'B',[orange,sea][j])
 t(x,137,['Red shows where the pilot intersects the upper mount.','The Ø5.10 × 3.40 recess leaves 0.35 mm above the pilot.'][j],3.35,'R',mute)
line(14,145,283,145)
t(14,155,'Three rear insert axes',4.3,'B')
for j,(name,a1,a2) in enumerate([('Left',(-5.9433,39.1716),(-5.9435,39.1714)),('Right',(5.8034,39.1716),(5.8032,39.1714)),('Lower',(-.0523,28.7894),(-.0525,28.7892))]):
 y=171+j*7
 t(14,y,name,3.35,'M');t(38,y,'%.4f,   %.4f'%a1,3.35);t(85,y,'%.4f,   %.4f'%a2,3.35)
t(14,163,'Hole',3.2,'B',sea);t(38,163,'Hotend X, Z',3.2,'B',sea);t(85,163,'Rear insert X, Z',3.2,'B',sea)
t(152,155,'Keep the tip at Z −0.64 mm in CAD',4.3,'B')
for j,txt in enumerate(['All three holes align within 0.001 mm. Lifting the nozzle to zero','would move the holes off the inserts by roughly 0.64 mm. The','new recess clears the top of the hotend without shifting it.','Confirm the printed bore and measure the actual tool offset.']):t(152,164+j*6.6,txt,3.45,'R',mute)
line(14,193,283,193,ink,.35);t(14,201,'V19 and V20 center sections at Y = 0     •     Model dimensions only     •     Print tolerance excluded',3.1,'M',mute);t(283,201,'FIT REVIEW     /     01',3.1,'B',sea,'right')
p.showPage();p.save()
