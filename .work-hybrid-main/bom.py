from orders import *
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit,ImageReader
from pypdf import PdfReader
import math
W,H=A4;L=36;R=W-36;B=R-L
for tag,f in [('N','Regular'),('B','Bold')]:fm.registerFont(TTFont(tag,'/usr/share/fonts/noto/NotoSans-'+f+'.ttf'))
ink='#142d3a';mut='#445f70';teal='#006962';wash='#e7f5f0';rule='#d4dfe1';red='#913b12';ochre='#fff1dc';white='#ffffff'
refs=json.loads(Path('onshape.txt').read_text())
prev=refs['savedV37'].split('/v/')[0]+'/v/'+refs['v36id']+'/e/'+refs['osOriginalURL'].split('/e/')[-1]
fout=out/'V37 Hybrid V2 - Illustrated BOM.pdf'
c=Canvas(str(fout),pagesize=A4,pageCompression=1)
c.setTitle('Trident R2 250 | Hybrid V2 | Illustrated bill of materials | V37')
c.setAuthor('Trident R2 250 project')
def moneyfmt(d):return f'{d:.2f}'.replace('.',',')
def text(x,y,s,z=10,b=False,color=ink,right=False,width=None):
 font='B' if b else 'N';s=str(s);w=fm.stringWidth(s,font,z)
 if width and w>width+.02:print('over width',s,w,width)
 c.setFillColor(C(color));c.setFont(font,z);(c.drawRightString if right else c.drawString)(x,H-y,s)
def link(x,y,label,url,z=10,right=False):
 w=fm.stringWidth(label,'B',z);x0=x-w if right else x
 text(x0,y,label,z,True,teal);c.linkURL(url,(x0,H-y-3,x0+w,H-y+z+1),relative=0,thickness=0)
 c.setStrokeColor(C('#88bdb4'));c.setLineWidth(.5);c.line(x0,H-y-2,x0+w,H-y-2)
def block(x,y,w,s,z=10,lh=14,color=mut,maxrows=4):
 lines=simpleSplit(s,'N',z,w)
 if len(lines)>maxrows:print('long',len(lines),s[:33])
 for i,line in enumerate(lines):text(x,y+lh*i,line,z,False,color)
 return y+lh*len(lines)
def box(x,y,w,h,col):
 c.setFillColor(C(col));c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def hr(y):box(L,y,B,.6,rule)
def image(f,x,y,w,h,url=None):
 i=ImageReader(str(f));a,b=i.getSize();sc=min(w/a,h/b);aa,bb=a*sc,b*sc;xx=x+(w-aa)/2;yy=H-y-h+(h-bb)/2
 c.drawImage(i,xx,yy,aa,bb)
 if url:c.linkURL(url,(xx,yy,xx+aa,yy+bb),thickness=0)
def header(n,category,title,sub):
 box(L,26,23,5,teal);text(L+31,32,'TRIDENT R2 250   /   HYBRID V2',8.7,True,mut)
 text(R,32,category.upper(),8.7,True,teal,True)
 text(L,71,title,24,True,width=B)
 block(L,93,B,sub,10,14,maxrows=2)
 hr(805);text(L,822,'15 DEC 2026     /     V37     /     COLD-FIT PROTOTYPE',8,True,mut)
 text(R,822,f'{n:02d}    /    05',8,True,mut,True)
def sub(x,y,s):text(x,y,s,12.5,True)
def ends():c.showPage()
header(1,'BILL OF MATERIALS','Hybrid V2 radial bed lift','For all three arms on the Trident R2 250. The quantities below include the front-left trial. The purchase list assumes the moving T-frame, Z drives and bed electrical parts are already available.')
image(out/'Screenshots/Installed in Main.jpg',L,118,B,173,refs['osOriginalURL'])
text(L,307,'Installed in Onshape Main',10,True);text(R,307,'Level  /  +65 mm center lift',9,False,mut,True)
box(L,322,B,24,ink)
for x,s,r in [(43,'ALIEXPRESS ITEM',0),(247,'FIT',1),(316,'PACK SIZE',1),(387,'ORDER QTY',1),(468,'GOODS',1),(552,'FREIGHT',1)]:text(x,338,s,8.2,True,white,r)
for i,p in enumerate(items):
 y=363+25*i
 if i%2==0:box(L,y-15,B,24,'#f0f5f6')
 text(43,y,str(i+1).zfill(2),8,True,mut)
 link(63,y,p['name'],p['link'],9.3)
 for x,val in [(247,p['need']),(316,p['pack']),(387,p['cart']),(468,moneyfmt(p['cart']*p['price'])),(552,moneyfmt(p['ship']) if p['ship'] else '-')]:text(x,y,val,9.6,x==387,teal if x==387 else ink,True)
hr(572);text(L,591,'NOK   /   Goods 581,67    +    shown shipping 67,72',10,True)
text(R,592,'649,39 kr',15,True,teal,True)
block(L,613,B,'The nine lines above are already in the cart. Order quantity is the pack count for a new order. No duplicate packs are needed. The estimate excludes cart-wide discounts and any tax at checkout. A dash means no separate shipping fee was shown for that line.',9.5,13.2,maxrows=3)
box(L,660,B,71,ochre);text(L+12,678,'Check the ball and sleeve before purchasing',11,True,red)
block(L+12,696,B-24,'The 16 mm ball needs the correct flat and blind thread depth. The sleeve in the cart has a 5 mm bore. The nominal CAD bore is 5.4 mm. See page 3 before committing to either item.',9.6,13,red,3)
link(L,754,'Open Main',refs['osOriginalURL']);link(157,754,'Edit bed in tab 20',refs['liveBedURL']);link(334,754,'Saved V37',refs['savedV37']);link(R,754,'Before V2 · V36',prev,10,True)
block(L,780,B,'Tap a product name or screenshot to open the listing. AliExpress may reset the option. Match the printed size, pack and SKU before ordering.',9,12,maxrows=2);ends()
for ix,(title,subtitle) in enumerate([('Rail and mounting screws','Both screw lengths use the same listing. Select the length separately for each line.'),('Ball, stud and sleeve','The ball and sleeve are trial options. Confirm their interface before ordering the full set.'),('Spacers, inserts and slot nuts','The hex spacer is sold in pairs. Order two pairs for the three joints.')]):
 header(ix+2,'ALIEXPRESS  /  ORDER DETAILS',title,subtitle)
 for i,p in enumerate(items[ix*3:ix*3+3]):
  y=114+i*229
  hr(y)
  text(L,y+22,str(p['num']).zfill(2),10,True,teal)
  text(L+24,y+22,p['name'],13,True,width=300)
  link(R,y+22,'Open AliExpress listing',p['link'],9.5,True)
  text(L,y+41,p['option'],10,True,red if p['tag']=='Verify' else mut,width=360)
  text(R,y+41,'Order '+str(p['cart'])+' × '+str(p['pack'])+' pc'+('s' if p['pack']>1 else ''),10,True,teal,True)
  image(p['pic'],L,y+48,B,95,p['link'])
  text(L,y+158,'SKU '+p['sku'],8.4,False,mut)
  text(R,y+158,f"Fit {p['need']}   /   {moneyfmt(p['price'])} kr per pack",9,True,ink,True)
  box(L,y+169,B,49,ochre if p['tag']=='Verify' else '#eff5f5')
  block(L+10,y+184,B-20,p['note'],9.3,12.5,red if p['tag']=='Verify' else mut,3)
 ends()
header(5,'ONSHAPE  /  FIT CHECK','Print and assemble one arm','The saved model is level. The 15° view is a regeneration test of the lift at zero center lift. Both use the original tilt controls in tab 20.')
for i,(n,tag) in enumerate([('Level Onshape','SAVED    /    0°    +65 mm'),('Tilted preview','PREVIEW    /    15°    330° downhill')]):
 x=L+(B+10)*.5*i
 image(out/f'Screenshots/{n}.jpg',x,120,(B-10)/2,118,refs['liveBedURL'])
 text(x,254,tag,8.5,True,teal)
hr(266);sub(L,288,'Make nine printed parts')
block(L,308,B,'For one trial, print 01 Arm FL, 04 Seat and 05 Top clamp once each. For the full lift, print 01 FL, 02 FR and 03 Rear once each, plus three seats and three clamps. The trial is part of the full count.',10,14,maxrows=3)
sub(L,357,'Keep the existing R2 hardware')
block(L,377,B,'Retain the three MGN9H blocks, T8 flange nuts, plate, 270 mm front and 210 mm center extrusions, heater and wiring. Keep the rear saddle and its two collars. Reuse the button heads below. Links are for replacements only.',9.7,14,maxrows=3)
but='https://www.aliexpress.com/item/1005006999030038.html'
for j,(name,count) in enumerate([('M3 × 8',12),('M3 × 10',10),('M3 × 25',2)]):
 x=L+j*176;link(x,430,f'{count} × {name} button heads',but,9.3);text(x,446,['T8 flanges','Vertical guide blocks','Rear saddle'][j],8.9,False,mut)
hr(458);sub(L,482,'Assembly order')
for j,(label,desc) in enumerate([
 ('Rail','Seat four rail inserts flush. Install the matched rail and short carriage from above. Use four M3 × 8 socket heads. Check for binding before fitting the shoe.'),
 ('Joint','Place the 8 mm sleeve and 10 mm hex on the M5 stud. Verify 25 mm from ball center to frame, 6.5 mm thread engagement in the ball and 5.5 mm above the hex.'),
 ('Clamp','Place the lower seat on the carriage, drop in the ball and fit the upper clamp over the hex. Seat four M3 × 20 screws diagonally. Confirm swivel and slide with the frame off.'),
 ('Test','Use a cold, independently supported dummy load. Check backlash, retention and cable travel. The geometry checks do not establish thermal performance or a safe operating angle.')]):
 y=505+j*50;text(L,y,str(j+1).zfill(2),9,True,teal);text(L+21,y,label,10,True);block(L+84,y,B-84,desc,9.5,13,maxrows=3)
hr(700);text(L,720,'Main document',11,True);link(L,739,'00 Printer',refs['osOriginalURL'],9.5);link(152,739,'20 Lift controls',refs['liveBedURL'],9.5);link(294,739,'29P Geometry',refs['srcModuleURL'],9.5);link(R,739,'29Q Radial motion',refs['newFeatureURL'],9.5,True)
block(L,762,B,'Suppress “Hybrid V2 radial lift 1” at the end of tab 20 to recover the magnetic seats. V36 is the full pre-change checkpoint. The active wiring and MultiHead Zero mount are retained.',9.3,13,maxrows=3)
ends();c.save()
with (out/'V37 order list.csv').open('w',encoding='utf-8-sig',newline='')as f:
 w=csv.writer(f);w.writerow(['Ref','Item','Exact cart selection','Trial pieces','Full lift pieces','Pieces per pack','Packs in cart','Additional packs','NOK/pack','NOK line','Shown shipping NOK','AliExpress link','SKU reference','Fit notes'])
 for p in items:w.writerow([p['num'],p['name'],p['original'],p['trial'],p['need'],p['pack'],p['cart'],max(0,math.ceil(p['need']/p['pack'])-p['cart']),p['price'],p['price']*p['cart'],p['ship'],p['link'],'SKU '+p['sku'],p['note']])
r=PdfReader(fout);assert len(r.pages)==5
links=[i.get_object()['/A']['/URI'] for pg in r.pages for i in pg.get('/Annots',[])]
assert all(links.count(p['link'])==3 for p in items)
print('pages',len(r.pages),'links',len(links),'size',fout.stat().st_size)
