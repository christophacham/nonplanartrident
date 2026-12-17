from PIL import Image,ImageDraw,ImageFont
import numpy as np
from pathlib import Path
dst=Path('../../outputs/R2 250/Industrial camera mounts')
src=Path('clean7')
fdir='/usr/share/fonts/TTF/'
def font(n,b=0,mono=False):
 name=('DejaVuSansMono' if mono else 'OpenSans')+('-Bold' if b else '' if mono else '-Regular')
 return ImageFont.truetype(fdir+name+'.ttf',n)
ink='#1c2c36';grey='#4e636e';red='#cb4325'
def put(x,y,s,size=25,c=ink,b=0,mono=False,a='la'):
 pen.text((x,y),s,font=font(size,b,mono),fill=c,anchor=a)
def line(x,y,z):pen.line((x,y,z,y),fill='#cbd3d6',width=2)
def art(k,x,y,w,h):
 im=Image.open(src/k).convert('RGB')
 im.thumbnail((w,h),Image.Resampling.LANCZOS)
 W,H=im.size
 screen.paste(im,(int(x+(w-W)/2),int(y+(h-H)/2)))
def bar(x,y,l):
 put(x,y,'R2   /   250',22,red,1,True);put(x+191,y,'IMX415    •    '+l,22,grey,1)
screen=Image.new('RGB',(1950,1630),'#ffffff');pen=ImageDraw.Draw(screen)
bar(62,44,'FRAME CAMERAS')
put(59,83,'One-piece camera mounts',58,ink,1)
put(1891,101,'Flat side down    /    Letter up',29,ink,1,False,'ra')
data={'C':('Rear left','Left face','50  /  112','17.00','3.85'),'E':('Front left','Front face','175  /  243','19.76','3.75'),'F':('Front right','Front face','52  /  119','19.76','3.50'),'G':('Rear right','Right face','189  /  240','17.85','4.35')}
for j,k in enumerate('EFGC'):
 x=62+(j%2)*925;y=194+(j//2)*676
 name,face,drop,height,fl=data[k]
 line(x,y,x+898)
 pen.rounded_rectangle([x,y+28,x+51,y+80],9,fill=red);put(x+25,y+53,k,32,'white',1,True,'mm')
 put(x+71,y+29,name,36,ink,1);put(x+897,y+36,face+'  ·  '+fl+' mm zoom',24,grey,0,False,'ra')
 art(k+'a.png',x,y+104,550,425); art(k+'m.png',x+560,y+104,338,425)
 put(x,y+558,'Post screws    '+drop+' mm',24,ink,1)
 put(x+897,y+558,'Print height    '+height+' mm',23,grey,0,False,'ra')
line(62,1544,1885);put(62,1566,'Measure both screw centres down from the top of the frame. Left and right are viewed from the front.',24,grey)
screen.save(dst/'Four mounts.jpg',quality=95,subsampling=0);screen.thumbnail((1000,900));screen.save('review.jpg',quality=92)
