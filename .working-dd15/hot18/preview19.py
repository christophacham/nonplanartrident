from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import mm as u
from reportlab.lib.colors import HexColor as H
from pathlib import Path
import math,os
from PIL import Image
import json
out=Path(os.environ['ROOT'])/'outputs'/'DownDraft19'
rpm=json.loads(Path('res.json').read_text())
file=Path('tmp/pdfs/compact19.pdf')
for tag,font in zip('RMB',['Regular','Medium','Bold']):pdfmetrics.registerFont(TTFont(tag,'/usr/share/fonts/noto/NotoSans-'+font+'.ttf'))
W,Y=320,231
p=Canvas(str(file),pagesize=(W*u,Y*u),pageCompression=1)
p.setTitle('DownDraft 4010   /   Installed nozzle clearance   •   V19')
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

logo();t(40,17,'DownDraft 4010    /    Installed clearance',6.6,'B');t(40,24,'Static all-direction slope with the silicone sock fitted',3.7,'M',mute);t(306,18,'V19',5.2,'B',sea,'right')
for j,(k,title) in enumerate(zip('BDCR',['Bambu','Dragon HF','Chube Compact','Rapido UHF'])):
 x=13+(j%2)*150;y=31+(j//2)*98
 rect(x,y,144,93,bg)
 img(k+'cone19',x+72,y+15,80)
 t(x+6,y+10,title,5.0,'B')
 t(x+138,y+10,'%.2f°'%rpm[k][0][0],5.6,'B',sea,'right')
p.showPage();p.save()
