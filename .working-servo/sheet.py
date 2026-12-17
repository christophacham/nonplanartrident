from PIL import Image, ImageDraw,ImageFont
from pathlib import Path
p=Path('../outputs/R2 250/Servo cutter dock')
def font(size,weight='SemiBold'):return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+weight+'.ttf',size)
dark='#152d3e';mut='#4b6473'
im=Image.new('RGB',(1752,954),'#f5f8fa');d=ImageDraw.Draw(im)
d.text((38,28),'TRIDENT R2 250    /    MAIN    /    V13',font=font(22),fill=mut)
d.text((35,62),'Retractable filament cutter dock',font=font(43),fill=dark)
d.text((1717,79),'MG90S     •     13 mm lift     •     Ø3 mm pin',anchor='ra',font=font(26),fill=dark)
# CAD panels and annotations
for x,w,fn,subtitle,caption in [(36,498,'whole.png','Front-left station','30A in the entry position'),(549,559,'close.png','Parked','Two guides carry the side load'),(1123,593,'Servo contact.png','Deployed','Guide hidden to show pin contact')]:
 s=Image.open(p/fn if fn=='Servo contact.png' else fn).convert('RGB')
 if fn=='Servo contact.png':s=s.crop((859,136,1496,780))
 im.paste(s.resize((w,630),Image.Resampling.LANCZOS),(x,149))
 d.text((x+2,803),subtitle,font=font(32),fill=dark)
 d.text((x+2,856),caption,font=font(25,'Regular'),fill=mut)
for rad,c in [(39,dark),(35,'#ffbb37')]:d.ellipse((113-rad,317-rad,113+rad,317+rad),outline=c,width=4)
im.save(p/'Servo cutter dock.png')
im.thumbnail((980,570));im.save('sheet.png')
