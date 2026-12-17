from catalog20 import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm as u
from reportlab.lib.colors import HexColor as H
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image
from pypdf import PdfReader
import math
for tag,font in zip('RMB',['Regular','Medium','Bold']):pdfmetrics.registerFont(TTFont(tag,'/usr/share/fonts/noto/NotoSans-'+font+'.ttf'))
W,Y=594,420
file=dest/'DD20 - All mount positions.pdf'
p=Canvas(str(file),pagesize=(W*u,Y*u),pageCompression=1)
p.setTitle('DownDraft 4010   /   All mount positions   /   V20')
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
logo();t(39,17,'DownDraft 4010   /   Installed hotends',8.3,'B')
t(39,25,'All 13 dedicated mounts, one adapted blank and our Bambu reference. Each tip follows its actual mounting face.',3.8,'R',mute)
t(580,14,'NONPLANAR     /     TRIDENT     /     V20',4.1,'B',sea,'right')
t(580,24,'STATIC FIT STUDY     •     A2     /     01 OF 01     •     mm     /     NTS',3.15,'M',mute,'right')
line(14,31,580,31,ink,.5)
note=dict(zip(codes20,['Pilot recess added','Heater faces front','Rear gap 0.41','Fused reference','V6 nozzle fitted','Standard length','Direct mount','CHC-V assembly','Short air version','Modified blank','Extender fitted','Check wire route','Check CAD body','Fan clash 0.38','Long air version']))
def zz(k):return ('%.2f'%dZ[k]).replace('-','−') if dZ[k]<=0 else '+%.2f'%dZ[k]
for j,group20 in enumerate(series):
 y=35.5+j*113
 tag=['LOW','MIDDLE','HIGH'][j]
 rect(14,y+1,23,106,ink if j!=1 else '#234354')
 t(25.5,y+10,tag,3.7,'B','#ffffff','center')
 t(25.5,y+16,'FAN',3.0,'M','#bfdfdb','center')
 t(25.5,y+90,'CENTER Z',2.75,'B','#bfdfdb','center')
 t(25.5,y+99,'%.2f'%(35.494+fps[group20[0]]),4.0,'M','#ffffff','center')
 for i,k in enumerate(group20):
  x=41+109*i;w=103
  t(x,y+5,code(k),3.7,'B',sea)
  t(x+8.1,y+5,name20[k],4.2,'B',ink,limit=64)
  t(x+w,y+5,'%.2f°'%ac[k],5.1,'B',sea,'right')
  rect(x,y+8,w,78,bg)
  img(k,'front',x+21,y+8.15,77.6)
  img(k,'section',x+73,y+8.2,47)
  line(x+43.7,y+55.3,x+w,y+55.3,'#ffffff',.85)
  img(k,'close',x+73,y+56,29.95)
  line(x+43.1,y+8,x+43.1,y+86,'#ffffff',.85)
  t(x,y+92,mount20[k],3.25,'B',ink,limit=46)
  t(x+w,y+92,note[k],3.12,'M',orange if k in 'BCXGR' else mute,'right',limit=52)
  line(x,y+94.6,x+w,y+94.6)
  t(x,y+100.4,'Seat Z',3.15,'M',mute);t(x+42,y+100.4,'%.2f'%seat[k],3.6,'M',ink,'right')
  t(x+w-46,y+100.4,'Tip Z',3.15,'M',mute);t(x+w,y+100.4,zz(k),3.6,'B',ink if dZ[k]==0 else orange,'right')
  t(x,y+106.5,'Duct gap',3.15,'M',mute);t(x+42,y+106.5,'%.2f'%min(data20[k]['gaps'][a][0] for a in ('duct33','duct34')),3.3,'M',ink,'right')
  t(x+w-46,y+106.5,'Limited by',3.15,'M',mute);t(x+w,y+106.5,'Hotend' if ac[k]==data20[k]['hot'][0] else 'Cover',3.25,'M',ink,'right')
line(14,374,580,374,ink,.5)
for i,(heading,lines) in enumerate([
 ('01     /     Bambu position',['All three screw centers align with the backplate inserts within','0.001 mm. The tip is 0.64 mm lower than nominal. The V20 upper','mount has a Ø5.10 × 3.40 recess for the Ø4.77 locating pilot.']),
 ('02     /     How to read the guides',['Each teal guide marks the first contact slope from horizontal in the','assembled model, outside a 0.75 mm nozzle radius. Side views hide','the ducts. The head and carriage use the same datum in each row.']),
 ('03     /     Fit limits',['The Goliath lead geometry touches the high fan. Confirm harness','routing and fan clearance before printing. The diagrams use the','source envelopes. No airflow, heat or motion testing is implied.'])]):
 x=14+i*191
 t(x,383,heading,3.95,'B',sea)
 for l,s in enumerate(lines):t(x,390+l*5.5,s,3.35,'R',mute,limit=182)
t(14,413,'REFERENCE GEOMETRY     /     Voron Design   •   Mellow   •   Trianglelab   •   Phaetus   •   AntHead   •   VzBoT   •   Tricorn   •   Chube',2.95,'M',mute)
t(580,413,'15 CONFIGURATIONS     /     DESIGN REVIEW',3,'B',ink,'right')
p.showPage();p.save()
assert len(PdfReader(file).pages)==1
print(file.stat().st_size)
