from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import os
out=Path(os.environ['R2'])/'Rear left flat bed'
im=Image.new('RGB',(2052,1184),'#F7F9FB');d=ImageDraw.Draw(im)
ink='#112d3c';teal='#00776F';red='#AA3839';sub='#4B6375'
def txt(x,y,v,n,c=ink,weight='SemiBold',anchor='la'):
 d.text((x,y),v,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+weight+'.ttf',n),fill=c,anchor=anchor)
txt(30,16,'TRIDENT R2    /    FLAT BED     •     REAR LEFT',24,teal,'Bold')
txt(30,60,'PTFE clearance depends on the approach',46)
txt(2018,73,'X 0     Y 250 mm',30,sub,'SemiBold','ra')
for j,(x,title,a,b,c)in enumerate([(30,'Along the left edge from the front','0.46 mm','0.44 mm at Y 245',teal),(1036,'Along the back edge from the right','0.16 mm','0.10 mm at X 47.5',red)]):
 d.rectangle((x,147,x+985,207),fill=c);txt(x+17,176,title,28,'white','SemiBold','lm')
 im.paste(Image.open('corner/side0%d.png'%j),(x,208))
 txt(x,993,'PTFE to frame at the corner',27,sub);txt(x+979,990,a,31,c,'Bold','ra')
 txt(x,1050,'Closest gap on approach',27,sub);txt(x+979,1047,b,30,c,'SemiBold','ra')
txt(31,1121,'The teal tube slides through the two red guides. The smaller gap leaves little room for print tolerances or vibration.',27,ink,'Regular')
im.save(out/'Both approaches.png');im.thumbnail((992,620));im.save('corner/approaches.png')
