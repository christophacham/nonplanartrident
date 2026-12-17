from render import *
import csv,shutil
bg='#EFF3F5';paper='#FAFBFC';ink='#182632';muted='#465A69';mint='#057E79';scarlet='#C01C31';hr='#BBC9D1'
path='/usr/share/fonts/Adwaita/'
def font(sz,b=False,mono=False):
 f=ImageFont.truetype(path+('AdwaitaMono-'+('Bold' if b else 'Regular') if mono else 'AdwaitaSans-Regular')+'.ttf',sz)
 if b and not mono:f.set_variation_by_name('Bold')
 return f
def write(x,y,s,sz=30,c=ink,b=False,mono=False,anchor='la'):
 d.text((x,y),s,font=font(sz,b,mono),fill=c,anchor=anchor)
def start(no,title,sub,h):
 global im,d
 im=Image.new('RGB',(2400,h),paper);d=ImageDraw.Draw(im)
 write(75,50,'R2  /  250      +      NONPLANAR TOOLCHANGER',26,scarlet,True,True)
 write(2325,50,'DESIGN REVIEW     /     '+str(no).zfill(2),26,muted,True,True,'ra')
 write(72,103,title,74,ink,True);write(76,212,sub,34,muted)
 d.line((76,287,2324,287),fill=hr,width=2)
def picb(n,x,y,w,h):
 a=Image.open(n+'-beauty.png').convert('RGBA')
 ratio=min(w/a.width,h/a.height);a=a.resize((round(a.width*ratio),round(a.height*ratio)),Image.Resampling.LANCZOS)
 d.rectangle((x,y,x+w-1,y+h-1),fill=bg)
 im.paste(a,(x+(w-a.width)//2,y+(h-a.height)//2),a)
def foot(s):
 y=im.height-103
 d.line((76,y,2324,y),fill=hr,width=2)
 write(76,y+30,s,27,muted)
def emit(n,name):
 im.save('sheet'+str(n)+'.png');im.save(out/(name+'.png'))
def h2():
 start(1,'One drive, one cooling system, five loaded tools','The H2 heater and clamp travel with the nozzle. The CPAP hose and both side ducts stay with the carriage.',1420)
 for j,(num,cap,x,w,a,bq) in enumerate([('together','Printing',76,630,'The motor engages the cartridge’s','feed gears through a rear coupling.'),('away','Cartridge released',726,990,'The fan, filament path and heater leads move together.','Three ball seats and a latch locate the cartridge.'),('loom','H2 wiring path',1736,588,'Leads turn behind the heater,','then rise in a protected channel.')]):
  picb(num,x,319,w,755)
  write(x,1102,'0'+str(j+1),27,mint,True,True);write(x+66,1090,cap,44,ink,True)
  write(x,1165,a,31,muted);write(x,1211,bq,31,muted)
 foot('Teal tube   /   PTFE            Amber sleeve   /   heater, sensor and fan loom            Grey hose   /   part cooling              •              Routing concept only')
 emit(1,'01 - H2 cartridge')
def options():
 start(2,'Two ways to clear the front of the bed','Each bar has five stations on 60 mm centres. Bay 1 is empty here because the H2 is on the carriage.',1510)
 for j,(name,title,sub,a,b) in enumerate([('upLift','A   /   Front lift','198 mm vertical travel','Keeps the front open. The drive rises about 144 mm','above the top frame, before the flexible loops.'),('upTray','B   /   Front slide','64 mm horizontal travel','Reaches the front edge with less travel. Allow about','133 mm in front of the frame for the open slides.')]):
  x=76+1142*j
  picb(name,x,318,1106,832)
  write(x,1180,title,48,ink,True);write(x+1100,1193,sub,30,mint,True,True,'ra')
  write(x,1260,a,33,muted);write(x,1306,b,33,muted)
 foot('Mockups at the same nominal nozzle height. The rack needs a clear transfer area and a verified bed position before it moves.')
 emit(2,'02 - Lift and slide')
def shortlist():
 start(3,'Seven inserts for a common cartridge','The nozzle tips share one reference plane. The mounting height and cooling fan position change for each hotend.',1490)
 picb('all',76,313,2248,799)
 for i,(name,face,ang,gap) in enumerate([('Bambu H2',46.14,20.15,15.84),('TZ-V6 v2',47.35,24.85,24.60),('HeatCore Air',56.8,24.85,24.60),('ACE + MZE',59.4,24.85,21.83),('Rapido HF',54,24.85,21.80),('Rapido X',62.7,23.55,21.80),('Goliath Air',69.25,24.85,23.45)]):
  x=279+i*307;write(x,1136,name,37,ink,True,False,'ma')
  write(x,1206,'%0.2f mm'%face,30,muted,False,True,'ma')
  write(x,1265,'%0.2f°'%ang,36,mint,True,True,'ma')
  if i>0:d.line((x-155,1146,x-155,1316),fill=hr,width=2)
 foot('Rows show mount face above tip and nominal contact angle with V9 ducts using the 0.75 mm rim. These are geometry limits, not operating tilts.')
 emit(3,'03 - Cartridge shortlist')
if __name__=='__main__':
 h2();options();shortlist()
