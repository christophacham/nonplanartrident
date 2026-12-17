from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os
from pathlib import Path
out=Path(os.environ['ROOT'])/'outputs'
p=Canvas("fitproof.pdf",pagesize=(1024,740))
p.setTitle('HeatCore 4 UHF Lite Air  /  DownDraft 4010 mount check')
for i,f in [('b','Bold'),('m','Medium'),('r','Regular')]:pdfmetrics.registerFont(TTFont(i,'/usr/share/fonts/noto/NotoSans-'+f+'.ttf'))
ink='#142d3a';teal='#006e67';muted='#465e6a';bg='#f3f6f7';amber='#b4471b'
def t(x,y,label,size=15,f='r',color=ink):
 p.setFont(f,size);p.setFillColor(C(color));p.drawString(x,740-y,label)
def line(x,y,u,v,color,dash=False):
 p.setLineWidth(1.9);p.setStrokeColor(C(color));p.setDash([5,3] if dash else []);p.line(x,740-y,u,740-v)
def zz(z):return 128+(85-z)*427/92
t(31,29,'TRIDENT     /     DOWNDRAFT 4010     /     PRELIMINARY FIT',12,'b',teal)
t(31,65,'HeatCore 4 UHF Lite Air on the RAPID mount',28,'b')
t(31,89,'Same frame and low fan on both sides. The side ducts are hidden to show the heatsinks.',15,'r',muted)
for j,(name,txt) in enumerate([('Bambu','Bambu   /   current DRGN mount'),('HeatCore','HeatCore Air   /   trial RAPID mount')]):
 x=31+j*490
 t(x,119,txt,17,'b',ink)
 p.drawImage(name+'.png',x,740-128-427,width=427*865/840,height=427)
 cx=x+208.5
 y=zz(35.49)
 line(x+48,y,x+287,y,teal,True)
 p.setFillColor(C(teal));p.circle(cx,740-y,3.3,fill=1,stroke=0)
 t(x+296,y+4,'Fan center',13,'b',teal)
 line(x+175,zz(-.6398),x+413,zz(-.6398),muted,True)
 if j==1:
  y=zz(45.7);line(x+155,y,x+287,y,amber,True)
  t(x+296,y+4,'Sink midpoint',13,'b',amber)
  line(x+209,zz(-2.8),x+278,zz(-2.8),amber)
  t(x+286,zz(-2.8)+5,'2.16 mm lower',13,'b',amber)
 else:t(x+256,zz(-.6398)-8,'Bambu tip height',13,'b',muted)
t(31,586,'What the side view shows',18,'b')
t(31,613,'The 54.0 mm RAPID seat puts the 56.8 mm HeatCore tip at Z −2.80 mm. The Bambu tip sits at Z −0.64 mm.',15)
t(31,637,'To keep that Bambu height, target a 56.16 mm seat. Recheck front fan placement and the exit path for the wires.',15)
line(31,662,989,662,'#cdd8da')
t(31,686,'Geometry estimate using Mellow’s HeatCore 4 STEP with the ALPS components omitted and Voron’s RAPID mount.',13,'m',muted)
t(31,708,'Thread fit, lead routing, cooling and heat transfer remain unverified. Lines show height and do not represent airflow.',13,'r',muted)
p.showPage();p.save()
