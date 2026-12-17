from scene import *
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
 write(75,50,'R2  /  250      +      HC4 ALPS   +   FRONT LIFT',26,scarlet,True,True)
 write(2325,50,'ONSHAPE   01     /     '+str(no).zfill(2),26,muted,True,True,'ra')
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
start(1,'HeatCore ALPS with split-cone cooling','One 15 mm CPAP inlet feeds two curved outlets. The gap between them lets the cartridge slide out with its wiring attached.',1430)
for i,(n,x,w,t,u,v) in enumerate([('toolF',76,665,'Assembled head','The drive and both air passages','stay on the carriage.'),('freed',765,865,'Open latches','Two jaws rotate out by 11.6°. The cartridge','clears the ducts by at least 4.11 mm in CAD.'),('lipsF',1654,670,'Outlet detail','A 0.20 mm tip gap gives 28.67°','local contact clearance.')]):
 picb(n,x,315,w,766)
 write(x,1122,t,44,ink,True);write(x,1203,u,31,muted);write(x,1247,v,31,muted)
foot('71B   /   Complete head      •      71A   /   Split cone F      •      72   /   Shared cartridge      •      Motion and flow estimates need bench testing.')
emit(1,'Head and cooling')
start(2,'Front lift and service paths','Five stations on a 60 mm pitch. T2 is fitted to the carriage and the other four cartridges are parked.',1562)
picb('live',76,324,984,990);picb('toplift',1082,324,1242,990)
write(76,1343,'Printer layout · level reference',39,ink,True);write(1082,1343,'Lift raised · 198 mm stroke',39,ink,True)
foot('Teal   /   PTFE       Amber   /   tool looms       Grey   /   common CPAP       The live 01 assembly retains the adjustable bed and its stored tilt.')
emit(2,'Lift and supply')
