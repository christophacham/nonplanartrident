from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import mm as u
from reportlab.lib.colors import HexColor as H
from pathlib import Path
import math,os
from PIL import Image
import json
out=Path(os.environ['ROOT'])/'outputs'/'DownDraft18'
rpm=json.loads(Path('res.json').read_text())
file=out/'DD18 - Hotend comparison.pdf'
for tag,font in zip('RMB',['Regular','Medium','Bold']):pdfmetrics.registerFont(TTFont(tag,'/usr/share/fonts/noto/NotoSans-'+font+'.ttf'))
W,Y=594,420
p=Canvas(str(file),pagesize=(W*u,Y*u),pageCompression=1)
p.setTitle('DownDraft 4010   /   Four hotends   •   V18')
p.setAuthor('Nonplanar')
ink='#182e3b';sea='#117b70';mute='#516674';orange='#b94d26';bg='#f3f6f7';rule='#d1dcdf';ice='#e2f2ef'
def rect(x,y,w,h,c):
 p.setFillColor(H(c));p.rect(x*u,(Y-y-h)*u,w*u,h*u,stroke=0,fill=1)
def line(x,y,X,V,c=rule,w=.25,d=False):
 p.setStrokeColor(H(c));p.setLineWidth(w*u);p.setDash([1.35*u,.75*u] if d else []);p.line(x*u,(Y-y)*u,X*u,(Y-V)*u)
def t(x,y,s,fs=3.3,f='R',c=ink,align='left',limit=None):
 p.setFillColor(H(c));p.setFont(f,fs*u);wide=pdfmetrics.stringWidth(s,f,fs)
 if limit and wide>limit:print('over',s,wide,limit)
 getattr(p,{'left':'drawString','right':'drawRightString','center':'drawCentredString'}[align])(x*u,(Y-y)*u,s)
def img(name,cx,top,h):
 f=name+'.png';w=h*Image.open(f).width/Image.open(f).height
 p.drawImage(f,(cx-w/2)*u,(Y-top-h)*u,w*u,h*u)
def logo():
 for i,c in enumerate(['#14ab96','#158678','#1c685f','#204556']):
  a=p.beginPath();a.moveTo(15*u,(Y-14-i*3.5)*u);a.curveTo(19*u,(Y-14-i*3.5)*u,20.5*u,(Y-11-i*3.5)*u,24*u,(Y-11-i*3.5)*u);a.curveTo(27.5*u,(Y-11-i*3.5)*u,29*u,(Y-14-i*3.5)*u,33*u,(Y-14-i*3.5)*u)
  p.setLineCap(1);p.setLineWidth(1.2*u);p.setStrokeColor(H(c));p.drawPath(a)
 p.setLineCap(0)
logo();t(40,18.4,'DownDraft 4010   /   Four hotends',9.0,'B')
t(40,26.4,'Same V17 carriage, rounded cover, low heatsink fan and DD13 ducts. Each hotend sits on its own mounting face.',3.9,'R',mute)
t(579,15.5,'NONPLANAR     /     TRIDENT     /     V18',4.1,'B',sea,'right')
t(579,25,'FIT STUDY     •     A2     /     01 OF 01     •     mm     /     NTS',3.1,'M',mute,'right')
line(15,32,579,32,ink,.55)
spec=[
('B','Bambu','V17 REFERENCE','DRGN   /   45.50','−0.64','2.34','13.04   /   12.81','1.42','Face contact','V17 rear inserts','0','355','Pilot needs checking','The Ø4.77 pilot overlaps the Ø4.50 bore.','Verify the 0.135 radial mismatch on the hardware.'),
('D','Dragon HF','PHAETUS','DRGN   /   45.50','0.00','2.50','12.40   /   12.17','2.11','4.26','4 × M2.5 × 8','0','370','Turn the heater block forward','The rear-facing sock overlaps the plate by 1.13.','Turning it 180° clears the body. Check the leads.'),
('C','Chube Compact','CHUBE','CHBC   /   47.20','0.00','3.52','12.40   /   12.17','1.43','0.41','4 × M3 × 8','1','385','Check the rear heater exit','Only 0.41 separates the cartridge and plate.','Allow for tolerances and the flexible leads.'),
('R','Rapido UHF','PHAETUS   /   GEN 1','D.UHF   /   62.50','0.00','4.17','12.40   /   12.17','2.72','3.84','4 × M2.5 × 8','1 + high front','370','Raise the fan and route the leads','Voron specifies a fan center 20 higher. Straight','leads hit the rear plate in the orientation shown.')]
for j,(k,name,mfr,mt,z,tip,duct,gap,back,fast,prints,weight,note,sub1,sub2) in enumerate(spec):
 x=15+j*142.5;w=136.5;cx=x+w/2
 t(x,40.3,'%02d   /   '%(j+1)+mfr,3.2,'B',sea);t(x,50,name,6.6,'B')
 t(x+w,49.6,mt,3.45,'M',mute,'right')
 rect(x,54,w,104,bg)
 img(k+'front',x+34,55,100);img(k+'side',x+102.5,55,100)
 for q,label in [(34,'FRONT'),(102.5,'RIGHT')]:t(x+q,156,label,2.6,'B',mute,'center')
 rect(x,160,w,81,bg)
 img(k+'seats',x+45.5,160.3,75)
 img(k+'detail',x+112,160.3,75)
 t(x+45.5,238.8,'MOUNT  /  DUCTS HIDDEN',2.6,'B',mute,'center')
 t(x+112,238.8,'HOTEND',2.6,'B',mute,'center')
 rect(x,243,w,44,bg);h=39.2;cc=x+46.4
 img(k+'lim',cc,245,h)
 ang=rpm[k][0][0];bare=rpm[k][1][0];scale=h/17.2
 y=245+14.6*scale
 for sign in [-1,1]:line(cc+sign*.75*scale,y,cc+sign*41,y-(41-.75*scale)*math.tan(math.radians(ang)),sea,.48,True)
 line(cc-40,y,cc+40,y,'#93b8b4',.19)
 t(x+94,250,'WITH SOCK',2.85,'B',sea);t(x+94,261,'%.2f°'%ang,9.4,'B',sea)
 t(x+94,272,'WITHOUT SOCK',2.85,'B',mute);t(x+94,281.5,'%.2f°'%bare,6.4,'M')
 t(x,294.5,'First contact',3.5,'B',ink);t(x+w,294.5,'V17 cover' if k=='R' else 'Silicone sock',3.5,'B',sea,'right')
 line(x,297.5,x+w,297.5,sea,.4)
 for i,(key,val) in enumerate([('Tip Z  /  exposed below sock',z+'   /   '+tip),('Outlet lip above tip, L  /  R',duct),('Duct gap  /  backplate gap',gap+'   /   '+back),('Mount hardware, proposed',fast),('Changed printed shapes vs V17',prints),('Estimated head mass','≈ '+weight+' g')]):
  y=304+i*7.8;t(x,y,key,3.45,'R',mute);t(x+w,y,val,3.55,'M',ink,'right');line(x,y+2.2,x+w,y+2.2,rule,.19)
 t(x,353,note,4.1,'B',orange,limit=w);t(x,359.6,sub1,3.45,'R',ink,limit=w);t(x,365.3,sub2,3.45,'R',ink,limit=w)
line(15,372,579,372,ink,.5)
for j,(title,lines) in enumerate([
 ('Reading the nozzle detail',['Dashed lines show the steepest plane from horizontal that clears','the assembled head in every direction, using the V17 0.75 mm','radial exclusion. Views look along each limiting projection.','This is a static geometric limit. Leave margin before motion.']),
 ('What stayed fixed',['The top alignment uses the mounting frame. The lower Onshape','row aligns the tips. Outlet heights use the lowest duct lips.','The higher Rapido front is required for a build and is excluded','from these views to keep the comparison consistent.']),
 ('Scope and sources',['Vendor CAD and Voron DownDraft mounts. Hardware models','show nominal reach. Leads are excluded from the body gaps.','Mass estimates use a shared 302 g allowance plus each module.','See the fit notes for assumptions. No flow or thermal test.'])]):
 x=15+j*191
 t(x,381,title,4.1,'B',ink)
 for a,v in enumerate(lines):t(x,388+a*5.72,v,3.37,'R',mute,limit=180)
p.showPage();p.save()
