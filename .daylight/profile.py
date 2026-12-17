from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import pickle,numpy as np,math
out=Path('../outputs/R2 250/Daylight options');ink='#142b39';grey='#48606b';paper='#f6f8f9';accent='#008574'
def title(x,y,t,size=26,color=ink,weight='Bold',anchor='lt'):
 d.text((x,y),t,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+weight+'.ttf',size),fill=color,anchor=anchor)
def pic(x,y,k,width,height):
 im.paste(Image.open(k+'.png').resize((width,height),Image.Resampling.LANCZOS),(x,y))
def finish(name,small):
 im.save(out/name,quality=96,subsampling=0);im.thumbnail((950,900));im.save(small+'.jpg',quality=93)
im=Image.new('RGB',(1820,1310),paper);d=ImageDraw.Draw(im)
title(40,32,'TRIDENT R2   /   250      •      MOUNT CONCEPTS                                           LEFT   +   FRONT   +   RIGHT',24,grey)
title(40,89,'Three 270 mm bars tucked under the top rails',50)
for i,k in enumerate(['A','B']):
 x=40+880*i
 title(x,191,k,36,accent);title(x+55,191,['Exposed LEDs','Frosted cover'][i],36)
 pic(x,255,'inside'+str(i)+'2',856,503)
 pic(x,772,'angle'+str(i)+'2',856,446)
 title(x,1244,['12.1 mm below rail   /   Open face','13.5 mm below rail   /   Snap-on lens'][i],26)
finish('Three rail mockup.jpg','pairsm')
im=Image.new('RGB',(1820,905),paper);d=ImageDraw.Draw(im)
title(38,34,'TRIDENT R2   /   250      •      MOUNT DETAIL',25,grey)
title(38,90,'45° toward the bed',46)
title(848,90,'Camera C   /   rear left',46)
pic(848,190,'camtight02',932,524)
title(848,751,'Both options clear the modeled view.',32)
title(848,813,'3.85 mm lens   •   Print head at centre   •   CAD preview',24,grey)
p=lambda x,y:(int(346+x*17),int(530+y*17))
def shape(pts,fill):d.polygon([p(*pt)for pt in pts],fill)
for j,b in enumerate(pickle.load(open('rail.p','rb'))):shape(b,ink if j==0 else paper)
title(346,260,'2020',24,ink,anchor='mm')
def at(s,h):return -4+(s+h)*.70710678,5.5+(h-s)*.70710678
def bar(a,b,c,e,col):shape([at(a,c),at(b,c),at(b,e),at(a,e)],col)
shape([(-9.3,0),(2,0),at(6.55,0),at(-6.55,0),(-9.3,8.8)],'#526477')
bar(-5.5,5.5,0,1.6,'#138879')
bar(-1.75,1.75,1.6,2.5,'#f3b034')
for a in [-6.55,5.65]:bar(a,a+.9,0,2.9,'#233748')
def leader(pt,pt2,end,t):
 d.line([pt,pt2,end],grey,3);x,y=pt;d.ellipse((x-5,y-5,x+5,y+5),fill='#00b09f');title(end[0]+12,end[1],t,23,ink,anchor='lm')
leader(p(9,-20),(553,190),(575,190),'Top hat seat')
leader(p(*at(5.5,0)),(440,508),(548,508),'1.6 mm to PCB')
leader(p(-7,4),(157,598),(157,598),'') 
title(42,552,'Carrier',22,grey)
d.line([p(-1.6,7.9),p(6.9,16.4)],'#dd9519',8);shape([(7.4,16.9),(5.25,16.15),(6.65,14.75)],'#dd9519')
title(477,757,'45°',32,ink)
title(41,843,'A   /   Exposed board, viewed end-on. Dimensions in mm.',23,grey)
finish('Section and camera.jpg','section')
