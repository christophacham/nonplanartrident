from look78 import *
from pr77 import txt,ink,green,photo,paper
from pathlib import Path
def renderfile(img,nm,f):
 img.save(dst/(nm+'.jpg'),quality=97,subsampling=0)
 img.thumbnail((1090,990));img.save(work/(f+'.jpg'),quality=95)
def pose(m,t,off,w,W,H,q=10):
 return photo(m,off,t,w,W,H,1.27,q)[0]
def exploded():
 mm={'Cover':ms['Cover']}
 for k,m in ms.items():
  if k=='Cover':continue
  h=4.8 if 'heat' in k else 24 if 'BHCS' in k else 16 if 'Bridge' in k else 13
  mm[k]=m.copy().apply_translation(h*U)
 for k,m in module.items():mm[k]=m.copy().apply_translation(8*U)
 return mm
def section78():
 res={}
 for k,g in geo().items():
  g=g.intersect(optic(b([0,0,8.85],[30,20,12])))
  if g.Volume()>.001:res[k]=mesh(g)
 cols['Barrel']='223242'
 res['Barrel']=mesh(optic(cyl([0,0,2.85],Z,2.66,.25)))
 return res
def sheet():
 im=Image.new('RGB',(2144,1524),paper);pen=ImageDraw.Draw(im)
 txt(pen,42,19,'DownDraft     /     M3 camera cover',50,ink,True)
 txt(pen,2095,36,'78     •     TRIDENT R2 250',28,green,True,'ra')
 txt(pen,45,103,'One red print carries the fan, V-seat and four Voron M3 heat-sets. The padded steel bridge sits inside the lower edge.',26)
 for i,(m,t,o,wd,nam,desc)in enumerate([(head('CPAP')|ms|camera,[0,-12,41],[27,-143,9],80,'CPAP','The original mounting positions stay accessible.'),(head('4010')|ms|camera,[0,-11,41],[-54,-133,7],82,'Dual 4010','The taper clears both side ducts.' )]):
  x=44+682*i
  im.paste(pose(m,t,o,wd,661,1110),(x,176))
  txt(pen,x,1305,nam,31,ink,True);txt(pen,x,1359,desc,23)
 x=1408
 im.paste(pose(head('CPAP')|ms|camera,[0,-15,11],[29,82,-143],44,691,513),(x,176))
 txt(pen,x,700,'Nozzle side',27,ink,True)
 im.paste(pose(ms|camera,[1,-19,15],[35,95,30],34,691,519),(x,769))
 txt(pen,x,1305,'Under the fan',31,ink,True);txt(pen,x,1359,'Two M3 × 6 button heads hold the bridge.',23)
 pen.line([45,1431,2097,1431],fill='#bac8ce',width=2)
 txt(pen,45,1450,'5 mm EZON    /    Six integrated LEDs    /    35.5° downward aim    /    Teal indicates the NC76 cable. The upper toolhead is cropped for clarity.',24)
 renderfile(im,'Installed','main')
def assembly():
 im=Image.new('RGB',(2120,1480),paper);pen=ImageDraw.Draw(im)
 txt(pen,43,22,'Camera retention     /     Assembly order',48,ink,True)
 txt(pen,2070,42,'78     •     SECTION AND HARDWARE',24,green,True,'ra')
 txt(pen,44,105,'Assemble the bridge with the cover off the head. Seat both ends of the steel strip evenly on the red shoulders.',26)
 im.paste(pose(exploded(),[0,-10,21],[87,130,-6],53,1112,1034),(44,182))
 txt(pen,45,1230,'Cover removed     /     Parts separated for clarity',28,ink,True)
 txt(pen,45,1281,'Teal pad on the lens collar. Keep the LEDs, glass and board clear.',24)
 x=1192
 im.paste(pose(section78(),P+2.85*D,-D*80,26,880,492),(x,182))
 txt(pen,x,698,'Through the lens collar',30,ink,True)
 for j,(name,l,r)in enumerate([('Insert first','Install the 5 × 4 mm brass inserts flush.','Clear supports from the wire channel.'),('Locate the camera','Seat the barrel between the two steps.','Lay the lead in the side channel.'),('Fit the bridge','Place the pad under the steel strip.','Tighten both screws evenly and check for play.')]):
  y=779+j*194
  txt(pen,x,y,'0'+str(j+1),25,green,True);txt(pen,x+65,y-2,name,28,ink,True)
  txt(pen,x+65,y+48,l,25);txt(pen,x+65,y+85,r,25)
 pen.line([44,1378,2072,1378],fill='#bac8ce',width=2)
 txt(pen,45,1406,'The installed pad is shown compressed. Select the free thickness after measuring the actual collar and bridge gap. Physically test retention before operation.',23)
 renderfile(im,'Assembly','assm')
if __name__=='__main__':sheet();assembly()
