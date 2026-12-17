from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
to=Path('../outputs/R2 250/Crossbow C')
im=Image.new('RGB',(1784,957),'#f8fafc');d=ImageDraw.Draw(im)
def txt(x,y,s,n,c='#162c3c',align='la',w='SemiBold'):
 d.text((x,y),s,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+w+'.ttf',n),fill=c,anchor=align)
d.rectangle((35,31,62,46),fill='#4d64af')
txt(80,22,'TRIDENT 250     /     V16',23,'#455e6c')
txt(34,59,'Crossbow C   /   Pivot and stop',47)
txt(1747,78,'MG90S    •    13 mm drop    •    Ø3 mm pin',26,'#385461','ra')
for j,(n,s,p) in enumerate([('up','Parked','0 mm drop  ·  Pin clear of the lever'),('down','Deployed','13 mm drop  ·  Rocker seated'),('actual','Trial press','Toolhead moves rearward to cut')]):
 x=36+j*575
 pic=ImageOps.fit(Image.open(n+'.png'),(561,615),Image.Resampling.LANCZOS)
 im.paste(pic,(x,148));txt(x,793,s,34);txt(x,849,p,26,'#4b6171',w='Regular')
txt(35,912,'CAD study   /   The contact view looks from the opposite side.',21,'#4b6171',w='Regular')
im.save(to/'C installed.png')
im.thumbnail((930,549));im.save('layout.png')
