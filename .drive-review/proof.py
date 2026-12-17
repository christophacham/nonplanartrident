from PIL import Image
from pathlib import Path
d=Path('../outputs/R2 250/V25 extruder review')
for n,title in [('system','01 Exploded drive'),('grip','02 Wheel gap'),('engaged','03 Engaged key'),('paused','04 Retracted key')]:
 i=Image.open(n+'-beauty.png');a=Image.new('RGB',i.size,'#edf1f4');a.paste(i,mask=i.split()[-1]);a.save(d/(title+'.png'))
