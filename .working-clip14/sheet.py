from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path('../outputs/R2 250/V14 inside clips')
im=Image.new('RGB',(1836,1190),'#f7f9fb');d=ImageDraw.Draw(im)
def text(x,y,words,size,color='#142c3e',wt='SemiBold',anchor='la'):
 d.text((x,y),words,fill=color,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+wt+'.ttf',size),anchor=anchor)
d.rectangle((38,35,64,49),fill='#d6202b')
text(79,23,'TRIDENT 250    /    INSIDE THE FRAME',23,'#526773')
text(35,58,'Push-in servo cable clips',48)
text(1797,76,'4 under the upper rail    +    2 on the rear upright',27,'#405868',anchor='ra')
for i,(name,title,cap) in enumerate([('loose','One clip, printed six times','10 mm long  ·  6 mm slot'),('rail','Wire inside the extrusion','Seat the lead first, then press in the clip.'),('bend','Inside rear corner','Continue to the existing cable anchors.')]):
 x=36+i*594
 im.paste(Image.open(name+'.png').resize((576,476),Image.Resampling.LANCZOS),(x,147))
 text(x,639,title,30)
 text(x,687,cap,25,'#435e71','Regular')
im.paste(Image.open('run.png').resize((1764,410),Image.Resampling.LANCZOS),(36,741))
im.save(p/'Inside 2020 routing.png')
im.thumbnail((880,600));im.save('final.png')
