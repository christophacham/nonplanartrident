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
 write(75,50,'R2  /  250      +      HEATCORE 4 UHF LITE   +   ALPS',26,scarlet,True,True)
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
def cell(x,w,y,j,n,cap,l1,l2,ht=750):
 picb(n,x,y,w,ht)
 write(x,y+ht+32,str(j).zfill(2),28,mint,True,True)
 write(x+64,y+ht+25,cap,42,ink,True)
 for i,t in enumerate([l1,l2]):
  sz=31
  while font(sz).getlength(t)>w-6:sz-=1
  write(x,y+ht+93+i*43,t,sz,muted)
def first():
 start(1,'One head, five pressure-sensing tools','Each cartridge keeps its filament, heater, temperature sensor, heatsink fan and ALPS board connected.',1405)
 cell(76,635,315,1,'seat','Ready to print','One motor runs the loaded feed gears.','The CPAP hose stays on the carriage.')
 cell(735,932,315,2,'remove','Straight withdrawal','The carriage backs away between the two ducts.','The closest sampled gap to a duct is 1.18 mm.')
 cell(1691,633,315,3,'wire','Probe wiring','The short loop clears the force ring.','The upper clamp takes the cable pull.')
 foot('Teal tube   /   PTFE             Amber sleeve   /   services             Grey hose   /   CPAP             Board and cable paths are provisional.')
 emit(1,'A - Tool and carriage')
def second():
 start(2,'A 65 mm stack with nozzle-contact probing','The ALPS plate sits 8.2 mm above the former seat. The nozzle and both CPAP outlets keep their relative height.',1405)
 cell(76,766,315,1,'unit','Sensor stack','Four screws hold the upper plate. Keep','the heatsink free below the sensing ring.')
 cell(866,684,315,2,'detail','Park and wipe','The tray sits 2 mm below the tip. Two','soft fins wipe the nozzle on withdrawal.')
 cell(1574,750,315,3,'probe','Touch the bed','Park the lift and verify the latch first.','Use one reference tool for the bed mesh.')
 foot('Nominal geometric clearance   /   24.85° from the 0.75 mm rim     •     24.60° with a 0.20 mm plane gap     •     Verify repeatability after swaps.')
 emit(2,'B - ALPS and probing')
def third():
 start(3,'A front lift for the R2 250','Two guides and a common shaft move five docks on a 60 mm pitch. The centre tool is active in the left view.',1520)
 cell(76,1111,315,1,'park','Parked above the gantry','The bar lifts 198 mm. Each parked tool can stay wired','for preheating while its own heatsink fan runs.',895)
 cell(1212,1112,315,2,'low','At the transfer height','The rack deploys at CAD Y 64 mm. Keep the bed and','the printed part clear across the full width of the rack.',895)
 foot('The guide assembly reaches about 232 mm above the top frame. The external take-up is a separate option. Both poses show a level, lowered bed.')
 emit(3,'C - Front lift')
def fourth():
 start(4,'Keeping the tube and cable clear','A sliding return wheel would store two millimetres of line for each millimetre of travel. Each tool needs its own path.',1430)
 cell(76,1111,315,1,'looprest','Tool parked high','The guide-to-tool run is about 144 mm. The wheel','moves back to store the excess tube and loom.',765)
 cell(1212,1112,315,2,'loopdraw','Tool at the far corner','The longest sampled run is about 482 mm. Moving the','wheel by 169 mm supplies the extra 338 mm.',765)
 foot('Optional routing study   /   R45 turns    •    About 366 mm total height above the frame    •    Spring force, end stops, friction and fatigue remain open.')
 emit(4,'D - Optional take-up')
if __name__=='__main__':first();second();third();fourth()
