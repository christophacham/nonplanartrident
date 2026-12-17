from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
p=Path('../outputs/R2 250/Printed Crossbow C')
def f(n,b='SemiBold'):return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+b+'.ttf',n)
im=Image.new('RGB',(1820,918),'#f7f9fb');d=ImageDraw.Draw(im)
d.rectangle((36,31,65,47),fill='#485fa5')
def text(x,y,s,n=32,col='#163145',b='SemiBold'):d.text((x,y),s,font=f(n,b),fill=col)
text(80,23,'TRIDENT 250    /    CROSSBOW C    /    V17',23,'#465d6c')
text(35,63,'Printed parts and insert locations',46)
d.text((1784,81),'3 × M3     /     2 × M2',font=f(27),fill='#435b6f',anchor='ra')
for i,(pic,title,txt,detail) in enumerate([('back','Bracket  /  M3','Two servo inserts on the back.','One more at the rocker pivot.'),('horn2','Horn adapter  /  M2','The stock horn seats in the pocket.','The follower threads into brass.'),('pin2','Rocker  /  M2','The flat-point screw grips the pin.','Secure it before fitting the pivot.')]):
 x=35+590*i
 im.paste(ImageOps.fit(Image.open(pic+'.png'),(569,557),Image.Resampling.LANCZOS),(x,151))
 text(x+1,730,title,33)
 text(x+1,786,txt,25,'#435b6f','Regular')
 text(x+1,827,detail,25,'#435b6f','Regular')
im.save(p/'Printed parts.png');im.thumbnail((920,475));im.save('poster.png')
