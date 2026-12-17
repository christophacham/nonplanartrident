from pathlib import Path
import json,os,csv
p=Path(os.environ['OUT'])
views=p/'Views'
fout=p/'4E V4 - hardware and fit guide.pdf'
u=json.loads(Path('onshape.txt').read_text())
def al(item):
    return 'https://www.aliexpress.com/item/'+item+'.html'
rod='https://www.chenghuibearing.com/product-model/PHS6/'
bush='https://www.123bearing.eu/accessories/bushes/bronze/bnz81010'
spec='https://www.berger-tools.co.uk/Screws_Nuts_Washers_Clamping__Supporting_Elements/Iso7379_Hexagon_Socket_Head_Shoulder_Screw_Ssb_Steel/PartPage/ISO7379-8-M6-25/'
hv='https://docs.hevort.com/bom/BOM_ZR_V2.6.htm'
parts=[
('Rod end','PHS6, M6 × 1 female, Right Thread',1,3,1,29.73,'1005008721384963','Check 30 centre to face, 9 ball width and 12 usable thread. Confirm grease fitting and free swivel.'),
('Cross pin','d6-M5 / 25mm (10pcs)',1,3,10,78.47,'1005004146573675','Smooth shoulder Ø6 × 25, M5 thread. Check nut locking engagement.'),
('Roll shaft','d8-M6 / 25mm (10pcs)',1,3,10,112.43,'1005004146573675','Check actual diameter, usable smooth length, surface, runout and thread engagement. Match to bushes.'),
('Plain bush','8 × 10 × 10 straight, SF-1 candidate',2,6,10,28.05,'32551479970','Nominal bronze bush in CAD. SF-1 is an alternative construction. Confirm installed fit, lubrication and temperature.'),
('Side spacer','6 ID × 9 OD × 2, one on each side',2,6,0,None,'','Free fit. Clamp only the inner ball. Check clearance at maximum angle.'),
('Thrust shim','8 ID × 14 OD × 0.5, select to fit',2,6,0,None,'1005010759625221','M8x14 kit is a lead. Verify thickness and ID. Allow free rotation after tightening.'),
('Cross-pin nut','M5 × 0.8 locking nut, AF8',1,3,0,None,'','Check actual nut height and prevailing torque at operating temperature.'),
('Matched guide','MGN12C short / 100mm',1,3,1,None,'1005008502351275','Reuse V2 or V3. Four rail holes on 25 mm pitch, 12.5 mm end distances.'),
('Rail and shoe','DIN 912 M3 × 8, 4 + 4 per arm',8,24,50,None,'32810872544','M3 50pcs, 8mm. Carrier screws have 3 mm nominal engagement into carriage.'),
('Travel stop','DIN 912 M3 × 16',4,12,50,None,'32810872544','4 mm engagement into tapped stop pads.'),
('Stop sleeve','3.2 ID × 6 OD × 12 tube',4,12,0,None,'','Use a rigid standoff. The end pads of the shoe hit the screw heads.'),
('Bridge screw','DIN 912 M5 × 16',2,6,0,None,'','About 5 mm protrusion. Verify head recess, slot nut and screw bottom clearance.'),
('Bridge nut','M5 lower-slot nut for 2020',2,6,50,None,'1005003678960619','Reuse three if available. Need six total. Check real profile and slot dimensions.'),
('Fork inserts','M3 × 5 OD × 4 heat set',4,12,30,None,'1005007197864691','For the T8 flange, reuse the stock flange and MGN9H mounting hardware.'),
('Printed forks','FL + FR + rear, one each',1,3,0,None,'','Fit trials only. Check strength, heat, print orientation and creep.'),
('Rail bridges','Aluminium FL + FR + rear',1,3,0,None,'','Finish flat. Tap rail and stop holes M3. Review machining radii.'),
('Roll carrier','Aluminium, three identical',1,3,0,None,'','Match bearing bore to actual press-fit spec, maintain concentricity.')]
with (p/'V4 bill of materials.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['Component','Specification in mm or listing option','One support','All three','Pack size if known','Packs for three if needed','Observed NOK per pack, goods only','Link or lead','Notes'])
    for name,typ,n,k,pack,cost,num,notes in parts:
        w.writerow([name,typ,n,k,pack or '',(k+pack-1)//pack if pack else '',cost or '',al(num) if num else '',notes])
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
c=Canvas(str(fout),pagesize=A4,pageCompression=1)
c.setTitle('Trident R2 250 | Hybrid V4 | Bed rails and fit guide | V4')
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
 box(L,26,23,5,teal);text(L+31,32,'TRIDENT R2 250   /   HYBRID V4',8.7,True,mut)
 text(R,32,category.upper(),8.7,True,teal,True)
 text(L,71,title,24,True,width=B)
 block(L,93,B,sub,10,14,maxrows=2)
 hr(805);text(L,822,'15 DEC 2026     /     V4     /     COLD-FIT PROTOTYPE',8,True,mut)
 text(R,822,f'{n:02d}    /    03',8,True,mut,True)
def sub(x,y,s):text(x,y,s,12.5,True)
def ends():c.showPage()
header(1,'DESIGN   /   MAIN','Rails under the bed','The PHS6 eye pivots on a pin in the printed Z fork. A shoulder screw turns in two bushes inside the teal carrier. This keeps the 100 mm MGN12C guides and the Trident T8 drives.')
image(views/'V3 and V4.jpg',L,123,B,166,u['B'])
text(115,303,'V3   /   Arm-mounted guide',10,True,mut);text(360,303,'V4   /   Bed-mounted guide',10,True,teal)
hr(320)
link(L,342,'4A   Adjustable lift',u['A']);link(204,342,'4B   Compare front arms',u['B']);link(R,342,'4C   Exploded bearing stack',u['C'],10,True)
image(views/'Bed rails.jpg',L,370,248,241,u['A'])
sub(302,390,'How to explore V4')
block(302,411,252,'In 4A, edit the V4 tilt feature below Import 1. The saved bed is at 20°, heading 5° and zero centre lift. All 262 bodies also regenerated at 30° and heading 101°. The main printer is still on V2.',9.7,14,maxrows=6)
sub(302,510,'What moved')
block(302,531,253,'The plate and shortened 2020 T-frame stay at their original level height. Pivot centres move 18 mm down. The rear pivot also moves 20 mm forward. The side stops now sit outside the fork sweep.',9.7,14,maxrows=6)
link(L,637,'4D   Motion equations',u['D'],9.7);link(R,637,'HevORT ZR 2.6 hardware reference',hv,9.7,True)
box(L,663,B,106,ochre)
text(L+12,684,'Bench-test one station first',11,True,red)
block(L+12,706,B-24,'The rolling shank is essential. A fixed housing would demand as much as 30° of sideways swivel at the eye. The ideal moving shank reduces that requirement to 3.90°. The fit, friction and bending stiffness of the shoulder screw and bushings need to be measured under load.',10,14,red)
ends()
header(2,'HARDWARE   /   NORWAY','One trial and three supports','Linked part names lead to AliExpress. The first four rows were checked on 15 December. Other links are sourcing leads or previously selected parts. All dimensions are in millimetres.')
box(L,123,B,24,ink)
for x,label,right in [(43,'COMPONENT',0),(153,'PART OR OPTION',0),(414,'TRIAL',1),(470,'FULL',1),(550,'PACK NOK',1)]:text(x,139,label,8.5,True,white,right)
for i,(name,typ,n,k,pack,cost,num,note) in enumerate(parts):
 y=162+i*22+(21 if i>=14 else 0)
 if i==14:
    box(L,455,B,21,wash);text(43,469,'CUSTOM   /   3 PRINTED PARTS AND 6 MACHINED PARTS',8.6,True,teal)
 if i%2==0:box(L,y-14,B,21,'#f1f5f7')
 if num:link(43,y,name,al(num),9.15)
 else:text(43,y,name,9.15,True)
 text(153,y,typ,9.25,width=217);text(414,y,n,9.4,False,ink,True);text(470,y,k,9.4,True,ink,True)
 text(550,y,moneyfmt(cost) if cost else '—',9.35,False,mut,True)
hr(550)
text(L,573,'Four quoted lines only',11.3,True);text(R,573,'308,14 kr',14,True,teal,True)
block(L,595,B,'Three right-hand eyes, one ten-pack of each shoulder size and one ten-pack of bushes. Excludes the remaining rows, shipping, tax, machining and printing. Quantities above count pieces used. The M5 slot nuts on the bridges are separate from the M5 locking nuts on the pins.',9.7,13.8,maxrows=4)
sub(L,673,'Check the supplier parts against the reference dimensions')
block(L,695,B,'PHS6 requires a 6 mm bore, a 9 mm inner ball width, an 18 mm head, 30 mm from eye centre to end and adequate M6 thread depth. The listed SF-1 bush is a possible alternative to a solid bronze sleeve. Verify installed ID, lubrication and temperature rating before fitting.',9.7,13.8,maxrows=4)
link(L,773,'PHS6 dimensions',rod,9.6);link(222,773,'Shoulder screw reference',spec,9.6);link(R,773,'Bronze sleeve reference',bush,9.6,True)
ends()
header(3,'ASSEMBLY   /   VALIDATION','Fit and motion checks','Use an independently supported, unpowered test rig. Nominal CAD threads are simplified. Review tolerances and assembly clearances with the actual purchased hardware.')
image(views/'Exploded joint.jpg',L,118,B,206,u['C'])
for i,(h,s) in enumerate([
 ('01   Mount the guides','Bolt each bridge to the lower 2020 slot first. Fit its rail with the matched block on it. Move the block aside to reach the rail screws. Fit the carrier to the block, then the four outboard stops.'),
 ('02   Fit the roll shaft','Seat both 8 × 10 × 10 bushes flush in the 23.9 mm carrier. Slide the 25 mm shoulder through the shims and bushes into the female eye. Select shims to remove excess end float while keeping free rotation.'),
 ('03   Attach the fork','Centre the eye using the two 2 mm spacers. Clamp the inner ball between the fork ears with the 6 mm shoulder and M5 locknut. Verify locking engagement, washer clearance and movement under load.'),
 ('04   Check the fit','The listed 8 mm shoulders span 7.95–7.98 mm. A loose fit can amplify motion at the eye, 42.5 mm away from the carrier centre. Measure reversal play cold and warm. Check for binding after cycling.')]):
 y=341+i*65
 text(L,y,h,9.9,True,teal);block(177,y,B-141,s,9.45,12.8,maxrows=4)
hr(595);sub(L,619,'What the geometry study establishes')
block(L,639,B,'At zero centre lift, the selected mesh pairs cleared 10,801 poses up to 30°. Minimum stop reserve was 3.55 mm. The sheet centre can move 51.19 mm sideways. Nozzle tracking needs the new bed transform. At 30°, the common centre-lift interval is about −25 to +5 mm using the assumed station stroke.',9.65,13.5,maxrows=4)
box(L,709,B,72,ochre)
text(L+12,729,'Before powered use',10.5,True,red)
block(L+12,748,B-24,'Check the toolhead, printed object, all wires and the entire machine. The flexible rear loop is omitted. The screen does not establish payload, service life, thermal stability or a printable 30° envelope.',9.5,13,red)
ends();c.save()
pdf=PdfReader(str(fout));print(len(pdf.pages),[len(pg['/Annots'])for pg in pdf.pages])
