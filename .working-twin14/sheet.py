from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
p=Path('../outputs/R2 250/Twin guide screw dock')
im=Image.new('RGB',(1816,976),'#f7f9fb')
d=ImageDraw.Draw(im)
def text(x,y,t,size,col='#152D40',w='SemiBold',a='la'):
 d.text((x,y),t,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+w+'.ttf',size),fill=col,anchor=a)
d.rectangle((38,31,64,47),fill='#d82630')
text(80,23,'TRIDENT 250    /    V14    /    FRONT LEFT',22,'#475e6c')
text(36,61,'Twin-guide cutter dock',46)
text(1778,80,'M3 hardware     /     2 mm hex key',28,'#405868',a='ra')
for j,(key,title,sub) in enumerate([('station','Installed','Internal lead and two return springs'),('mount','Mounting hardware','Two T-nuts and four heat-set inserts'),('guide','Slide assembly','Ø4 mm smooth shoulders, M3 ends')]):
 x=36+588*j
 pic=Image.open(key+'.png')
 pic=ImageOps.fit(pic,(568,654),Image.Resampling.LANCZOS)
 im.paste(pic,(x,144))
 text(x,820,title,32)
 text(x,877,sub,26,'#465e70','Regular')
im.save(p/'V14 screw dock.png')
im.thumbnail((920,600));im.save('sheet.png')
