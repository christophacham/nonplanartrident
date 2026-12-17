from PIL import Image, ImageFont,ImageDraw
from functools import lru_cache
@lru_cache(None)
def font(n,w='SemiBold'):return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+w+'.ttf',n)
im=Image.new('RGB',(1940,1086),'#F8FAFB');dr=ImageDraw.Draw(im)
ink='#122D3D';slate='#465E6D';good='#007972';bad='#AD313C'
def text(x,y,msg,n,c=ink,w='SemiBold',anchor='la'):dr.text((x,y),msg,font=font(n,w),fill=c,anchor=anchor)
text(40,23,'TRIDENT R2   /   V32     •     REAR-LEFT TRAVEL',20,slate,'Bold')
text(40,64,'Two ways the same loop can settle',46)
text(1898,74,'X 0    Y 235 mm',32,slate,anchor='ra')
for x,prefix,lab,col,num,desc in [(40,'out','01    Arriving along the left edge',good,'39.4 mm','The modeled hose clears the corner.'),(978,'ret','02    Returning from the right',bad,'20.5 mm','The loop folds back. The model flags clip contact.')]:
 dr.rectangle((x,148,x+921,209),fill=col);text(x+21,178,lab,26,'white','SemiBold','lm')
 im.paste(Image.open(prefix+'0.png'),(x,210))
 text(x,925,'Tightest CPAP bend',26,slate);text(x+915,921,num,31,col,'Bold','ra')
 text(x,974,desc,26)
text(40,1042,'Calculated shapes at one head position. The folded result violates the fit limits. Actual bend and clip friction need a physical check.',21,slate,'Regular')
im.save('Rear left.png');im.thumbnail((1120,770));im.save('board.png')
