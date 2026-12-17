from fresh79 import *
import ezdxf,shutil
from PIL import Image,ImageDraw,ImageFont
def flat():
 f=dst/'79 Strap.dxf'
 file=ezdxf.readfile(f)
 for e in file.modelspace():
  if e.dxftype()=='LINE':
   for k in ['start','end']:
    x,y,z=e.dxf.get(k);e.dxf.set(k,(x,y,0))
  else:
   x,y,z=e.dxf.center;e.dxf.center=(x,y,0)
 file.saveas(f)
 file=ezdxf.readfile(f)
 assert file.units==4
 from ezdxf import bbox
 sp=file.modelspace();bounds=bbox.extents(sp)
 assert np.allclose(bounds.size,[18.50,6.0,0])
 assert [tuple(e.dxf.center) for e in sp.query('CIRCLE')]==[(-6.8,0,0)]
 assert all(e.dxf.radius==1.68 for e in sp.query('CIRCLE'))
 print('DXF',bounds.size,len(sp))
def drawing():
 im=Image.new('RGB',(2080,1400),'white');d=ImageDraw.Draw(im)
 dark='#183345';teal='#086f70';steel='#d9e5e8'
 def tx(x,y,t,z=34,b=False,c=dark,a='mm'):
  d.text((x,y),t,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+('Bold' if b else 'SemiBold')+'.ttf',z),fill=c,anchor=a)
 def line(p,c=dark,t=4):d.line(p,fill=c,width=t)
 def dim(x1,y1,x2,y2,t):
  line([(x1,y1),(x2,y2)],teal,3)
  if y1==y2:
   for x,j in [(x1,1),(x2,-1)]:d.polygon([(x,y1),(x+j*24,y1-8),(x+j*24,y1+8)],fill=teal)
   xx=(x1+x2)/2;d.rectangle((xx-79,y1-26,xx+79,y1+26),fill='white');tx(xx,y1-2,t,37,True,teal)
  else:
   for y,j in [(y1,1),(y2,-1)]:d.polygon([(x1,y),(x1-8,y+j*24),(x1+8,y+j*24)],fill=teal)
   tx(x1+80,(y1+y2)/2,t,37,True,teal)
 tx(66,71,'79    /    Camera strap',56,True,a='lm')
 tx(2000,71,'STAINLESS STEEL    •    1.00 mm    •    QTY 1',32,True,teal,'rm')
 line([(67,139),(2014,139)],'#8ea2ac',2)
 a,b=268,1748;yy=697;h=240;rad=52
 d.rounded_rectangle([a,yy-h,b,yy+h],rad,fill=steel,outline=dark,width=6)
 for x in (a,b):line([(x,yy-44),(x,210)],teal,2)
 dim(a,233,b,233,'18.50')
 for x in [524]:
  line([(x,321),(x,yy-h)],teal,2)
  d.ellipse([x-134.4,yy-134.4,x+134.4,yy+134.4],fill='white',outline=dark,width=5)
  line([(x,yy-167),(x,yy+165)],teal,2)
 dim(268,351,524,351,'3.20')
 line([(199,yy),(1740,yy)],teal,2)
 for q in [yy-h,yy+h]:line([(b-rad+14,q),(1866,q)],teal,2)
 dim(1834,yy-h,1834,yy+h,'6.00')
 tx(980,576,'Ø3.36 THROUGH',35,True)
 line([(799,576),(706,576),(639,626)],dark,3)
 tx(1470,824,"PLAIN END INTO POCKET",29,True,teal)
 line([(286,924),(213,997),(96,997)],dark,3)
 tx(97,1038,'4 × R0.65',32,True,a='lm')
 d.rectangle([a,1099,b,1169],fill=steel,outline=dark,width=5)
 line([(b,1099),(1875,1099)],teal,2);line([(b,1169),(1875,1169)],teal,2)
 dim(1834,1099,1834,1169,'1.00')
 line([(66,1253),(2014,1253)],'#8ea2ac',2)
 tx(66,1321,'Nominal dimensions in mm. Centre the hole across the width. Deburr both faces and keep flat.',31,False,a='lm')
 tx(2015,1321,'DO NOT SCALE',29,True,teal,'rm')
 im.save(dst/'Strap drawing.png')
 im.thumbnail((880,700));im.save(work/'dim.png')
if __name__=='__main__':flat();drawing()
