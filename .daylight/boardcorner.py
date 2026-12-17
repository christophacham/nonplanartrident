from PIL import Image,ImageDraw,ImageFont
import numpy as np
from pathlib import Path
out=Path('../outputs/R2 250/Daylight options')
ink='#162b3e';gray='#445f71';bg='#f4f7f8';teal='#007f79'
def start(x,y):
 global im,d
 im=Image.new('RGB',(x,y),bg);d=ImageDraw.Draw(im)
def lab(x,y,t,s=28,c=ink,style='Bold',anchor='lt'):
 d.text((x,y),t,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+style+'.ttf',s),fill=c,anchor=anchor)
def pic(x,y,name,W,H):im.paste(Image.open('corner'+name+'.png').resize((W,H),Image.Resampling.LANCZOS),(x,y))
def save(name):
 im.save(out/(name+'.jpg'),quality=97);im.thumbnail((980,790));im.save(name+'.jpg',quality=94)
start(1860,708)
lab(36,28,'TRIDENT R2 250    /    FRONT-RIGHT CORNER                                        CONCEPT REVIEW',23,gray)
lab(36,81,'A removable cover over the wire bend and screws',47)
for i,(title,desc,j) in enumerate([('Current 80F','Exposed jumper between rails',0),('A    Graphite corner','Same three boards and lenses',2),('B    Illuminated corner','New LEDs behind a frosted insert',3)]):
 x=36+600*i;pic(x,171,'detail'+str(j),584,369);lab(x,576,title,33);lab(x,636,desc,25,gray,'SemiBold')
save('Corner options')
start(1800,1240)
lab(38,28,'TRIDENT R2 250    /    UNDER THE TOP FRAME                                     45° LIGHTS    •    CONCEPT ONLY',23,gray)
lab(38,84,'Same three light positions, two ways to finish the perimeter',43)
for i,(name,txt1,txt2) in enumerate([('A    Continuous black trim','Four removable corners and two rear sections.','Only the existing three light bars glow.'),('B    Continuous light','Same split lines with additional light sources.','Diffuser joints and corner brightness need testing.')]):
 x=38+873*i;lab(x,174,name,33,teal);pic(x,233,'whole'+str(i+2),849,849);lab(x,1114,txt1,27);lab(x,1164,txt2,25,gray,'SemiBold')
save('Perimeter options')
start(1680,1050)
lab(40,33,'OPTION A    /    TOP VIEW    •    DIMENSIONS ARE APPROXIMATE',24,gray)
lab(40,88,'Keep the carriers. Split the new trim into six pieces.',43)
def xy(x,y):return round(113+1.87*x),round(930-1.87*y)
def seg(ps,c,w=32):d.line([xy(x,y)for x,y in ps],c,w,joint='curve')
seg([(0,0),(390,0),(390,390),(0,390),(0,0)],'#d6e0e5',39)
for x in [0,390]:seg([(x,87),(x,357)],ink);seg([(x,87),(x,357)],'#ffe1a0',12)
seg([(86,0),(356,0)],ink);seg([(86,0),(356,0)],'#ffe1a0',12)
for j,line in enumerate([[(0,82),(0,30),(30,0),(81,0)],[(361,0),(390,30),(390,82)],[(0,362),(48,390)],[(342,390),(390,362)],[(52,390),(193,390)],[(197,390),(338,390)]]):
 seg(line,teal if j<4 else '#487b9d')
 x,y=xy(*[(44,41),(346,41),(38,348),(352,348),(120,362),(270,362)][j])
 d.ellipse((x-23,y-23,x+23,y+23),fill=ink)
 lab(x,y,str(j+1),25,'white','Bold','mm')
lab(478,172,'REAR',21,gray,anchor='mm');lab(478,986,'FRONT',21,gray,anchor='mm')
lab(478,509,'3 × 270 mm',44,ink,anchor='mm');lab(478,573,'Existing boards stay in place',26,gray,anchor='mm')
for i,(a,b,c)in enumerate([('1 + 2   Front corners','Bridge the unequal gaps.','Leave screw access under each cap.'),('3 + 4   Rear corners','Turn the trim around the rear posts.','Allow the feed to exit inside on the right.'),('5 + 6   Rear trim','Two matching 145.5 mm sections.','Check the PTFE inlet and rear clips.')]):
 y=216+175*i;lab(943,y,a,32,teal);lab(943,y+54,b,27);lab(943,y+99,c,25,gray,'SemiBold')
d.line((943,740,1630,740),'#bccdd4',3);lab(943,776,'Bambu Lab H2S',33);lab(943,836,'340 × 320 mm bed',28);lab(943,889,'Target each new part under 160 mm.',26,gray);lab(943,940,'Concept split only. No print files yet.',24,gray,'SemiBold')
save('Corner print map')
