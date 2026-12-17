from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
w=Path('../outputs/R2 250/Daylight options')
ink='#112e40';slate='#455e69'
def label(x,y,s,sz=28,clr=ink,bold=True):
 d.text((x,y),s,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+('Bold'if bold else'SemiBold')+'.ttf',sz),fill=clr,anchor='lt')
def add(f,x,y,w,h):
 canvas.paste(Image.open(f+'.png').resize((w,h),Image.Resampling.LANCZOS),(x,y))
def save(path,preview):
 canvas.save(w/path,quality=96,subsampling=0)
 canvas.thumbnail((900,950));canvas.save(preview,quality=93)
canvas=Image.new('RGB',(1680,1358),'#f5f7f8');d=ImageDraw.Draw(canvas)
label(44,34,'TRIDENT R2 250    /    LEFT SIDE                                       CONCEPTS ONLY',24,slate)
label(42,87,'Inside the left rail, below the top hat',48)
label(44,159,'Looking from inside the chamber. Front is left. Camera C is at the rear. Amber marks the proposed white light.',26,slate,False)
for j,(k,name,t1,t2,t3) in enumerate([('A','270 mm   /   Full length','Matches the right light.','Uses the three existing 270 mm bars.','CPAP hose crosses this position.'),('B','158 mm   /   Forward','Leaves the rear corner open.','Requires one shorter board.','About 5 mm to sampled CPAP points.'),('C','No left bar','Keep the front and right bars only.','No extra mount or left jumper.','Less light from the left.')]):
 y=224+j*372;add(k+'-side',43,y,624,358);d.rounded_rectangle((710,y+32,780,y+102),9,fill=ink);label(732,y+49,k,37,'white')
 label(804,y+44,name,39)
 label(712,y+139,t1,34)
 label(712,y+202,t2,29,slate,False)
 label(712,y+264,t3,29,'#aa491c'if k=='A'else slate,False)
 if j<2:d.line((711,y+357,1634,y+357),fill='#bdcdd4',width=2)
save('Mount choices.jpg','choicessm.jpg')
canvas=Image.new('RGB',(1680,723),'#f5f7f8');d=ImageDraw.Draw(canvas)
label(41,28,'CAMERA C    /    REAR LEFT    •    3.85 mm    •    CAD SIGHTLINES',25,slate)
for j,(f,title,desc) in enumerate([('oldshot','Restored layout  /  80B','Red marks the existing left light and its mounts.'),('A-camera','Options A, B and C','No lighting hardware crosses the nozzle sightlines.')]):
 x=39+815*j;label(x,94,title,37);add(f,x,166,788,443);label(x,638,desc,26,slate,False)
save('Camera C.jpg','ccsm.jpg')
