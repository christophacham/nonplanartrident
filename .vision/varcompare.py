from pathlib import Path
from zoptic import *
exec(Path('renderprint.py').read_text().split('cc[2]=newC')[1].split('a=Image.new')[0])
img=Image.new('RGB',(1690,1190),'#eff3f6')
draw=ImageDraw.Draw(img)
draw.text((32,16),'C    /    Same position, four focal lengths',font=font(39,'Bold'),fill='#123043')
draw.text((34,76),'IMX415   •   120 × 120 × 100 mm print   •   Head at centre   •   Ideal lens, full sensor width, no focus blur',font=font(23),fill='#415968')
for j,lens in enumerate([2.8,5,12,50]):
 deg=2*np.degrees(np.arctan(2.784/lens))
 p,t,_=focals(deg)[0];x=30+826*(j%2);y=130+525*(j//2)
 im=ray.render((p,t,deg),912,513).resize((800,450),Image.Resampling.LANCZOS)
 img.paste(im,(x,y))
 draw.text((x,y+460),f'{lens} mm',font=font(30,'Bold'),fill='#143245')
 draw.text((x+795,y+464),f'{deg:.1f}° horizontal',anchor='ra',font=font(24),fill='#3c586b')
img.save('../outputs/R2 250/Rear C - lens comparison.jpg',quality=95)
img.thumbnail((930,720));img.save('vl.jpg',quality=94)
