from bom3 import *
out=p
views=p/'Views'
fout=p/'29Y Hybrid V3 - buying and fit guide.pdf'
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
c.setTitle('Trident R2 250 | Hybrid V3 | Illustrated bill of materials | V3')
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
 box(L,26,23,5,teal);text(L+31,32,'TRIDENT R2 250   /   HYBRID V3',8.7,True,mut)
 text(R,32,category.upper(),8.7,True,teal,True)
 text(L,71,title,24,True,width=B)
 block(L,93,B,sub,10,14,maxrows=2)
 hr(805);text(L,822,'15 DEC 2026     /     V3     /     COLD-FIT PROTOTYPE',8,True,mut)
 text(R,822,f'{n:02d}    /    03',8,True,mut,True)
def sub(x,y,s):text(x,y,s,12.5,True)
def ends():c.showPage()
header(1,'DESIGN REVIEW','An M4 rod end for the Trident bed','The M4 rod end turns on a cross pin. The orange bracket turns on two shielded bearings. Together they let the bed tilt while keeping the original three pivot centres and radial guides.')
image(views/'V2 and V3.jpg',L,125,B,280,u['S'])
text(139,421,'V2    /    Printed socket',11,True,mut)
text(329,421,'V3    /    SA4 with 694ZZ pair',11,True,teal)
hr(438)
link(L,461,'29S    Compare the joints',u['S']);link(239,461,'29T    Compare arms',u['T']);link(R,461,'29W    Pose the lift',u['W'],10,True)
image(views/'20 degree lift.jpg',L,481,215,200,u['W'])
sub(274,501,'What changed in Main')
block(274,522,278,'The original printer still uses V2. The separate 264-part V3 lift is saved at 20° tilt, heading 5° and zero centre lift. Edit its Bed feature to change the pose. Suppress the last feature to restore V2 in this copy.',10,14,maxrows=6)
sub(274,616,'One trial before three sets')
block(274,638,278,'Start with a complete SA4T/K and two 694ZZs. Measure the parts before commissioning the saddle and bracket. The mounting arms are also custom.',10,14,maxrows=4)
box(L,701,B,80,ochre)
text(L+12,722,'CAD study only   /   physical qualification pending',11,True,red)
block(L+12,742,B-24,'The seller does not state SA4 swivel, load rating or running clearance. The second pivot is passive. Check real friction, play and return accuracy before relying on the motion model.',10,14,red)
ends()
header(2,'PURCHASE LIST   /   NORWAY','AliExpress parts for three supports','Click a part name for its listing. Match the option text if the page defaults to another size. Quantities cover a complete lift and include any pieces used in the first trial.')
box(L,125,B,23,ink)
for x,v,r in [(43,'PART',0),(151,'SELECT',0),(390,'USE',1),(474,'ORDER',1),(550,'NOK',1)]:text(x,140,v,8.6,True,white,r)
choices=['Right Thread · M4 · male SA4T/K','694ZZ · 4 × 11 × 4 mm','d4-M3 · 4mm (10pcs)','d4-M3 · 12mm (10pcs)','M4x6 kit · five thicknesses','M4 25pcs · DIN 6923','20-M4 20pcs · EU 2020','12.9 Class steel · M3 50pcs · 6mm','MGN12C · 100mm','12.9 Class steel · M3 50pcs · 8mm']
for i,(nm,id,_,a,b,d,q,v,ship,note) in enumerate(parts):
 y=164+i*24+(22 if i>=8 else 0)
 if i==8:
    box(L,341,B,22,wash);text(43,355,'REUSE FROM V2 IF AVAILABLE    /    EARLIER CART PRICES',8.5,True,teal)
 if i%2==0:box(L,y-15,B,23,'#f0f4f7')
 link(43,y,nm,url(id),9.2);text(151,y,choices[i],9.2,width=207)
 text(390,y,str(b) if i!=4 else 'kit*',9.3,False,ink,True)
 text(474,y,f'{q} × {d}',9.3,True,teal,True)
 text(550,y,moneyfmt(cost[i]),9.5,False,ink,True)
hr(414)
text(L,437,'V3 hardware    219,61 kr',13,True,teal);text(R,437,'With rails and rail screws    502,40 kr',12,True,ink,True)
block(L,458,B,'Goods only. VAT, shipping and machining are excluded. Single-item shipping showed 22,10 kr for the eye and 14,65 kr for the slot nuts. Several Choice items showed free shipping above 104,77 kr. Recheck the combined basket before paying.',9.6,13.6,maxrows=4)
block(L,513,B,'* One kit has ten shims per thickness. Use 0.5 + 0.2 mm inside each bearing. Under four heads use 0.5 mm each. Under the two remaining heads use 0.3 + 0.2 mm each. Verify the actual stack.',9.5,13.2,maxrows=3)
sub(L,568,'Read the M4 row before buying')
image('dim.jpg',L,577,B,70,url(parts[0][1]))
block(L,665,B,'The dash in the angle column matters. For this bracket, request at least ±8° of free swivel under the intended load. The 14 mm head, 7 mm ball width, 4 mm bore and 30 mm centre-to-tip length are the fit references. The female SI4 and the M8 ATV fitting do not interchange with this part.',9.6,13.6,maxrows=4)
box(L,721,B,61,wash)
text(L+12,740,'Quote the nine machined parts separately',10.5,True,teal)
block(L+12,758,B-24,'One front-left arm, one front-right arm, one rear arm, three identical saddles and three identical swing brackets. These could dominate the final cost.',9.6,13.2,maxrows=2)
ends()
header(3,'ASSEMBLY AND CHECKS','How the joint is retained','All sizes are in millimetres. Threads, bearing internals and the extrusion nut are simplified. Measure samples and set machining tolerances before releasing any part for manufacture.')
image(views/'Exploded V3.jpg',L,130,196,277,u['X'])
link(L+4,422,'29X   Exploded joint in Onshape',u['X'],9)
for i,(head,detail) in enumerate([
 ('01    Bolt the saddle down first','Four M3 × 6 screws pass through a 3.2 mm foot into the short MGN12C. Check thread depth. Fit a bare saddle before adding the swing bracket.'),
 ('02    Pin the rod end','Install the SA4 with the long shoulder screw through its inner ball. Tighten against the inner faces. Check the outer housing still rotates and the screw cannot bottom.'),
 ('03    Support the bracket','Place the bracket between the uprights. Fit the shims and bearings from the outside. Short shoulder screws clamp inner races only. Check both bearings turn freely.'),
 ('04    Lock the bed connection','Set the centre 25 mm below the extrusion. Hold the eye aligned while securing the flange nut. Check the slot nut seats fully and the shank clears the slot bottom.')]):
 y=139+i*78
 text(248,y,head,10.8,True);block(248,y+17,306,detail,9.2,12.8,maxrows=4)
hr(453);sub(L,477,'Where the model needs physical evidence')
for i,(n,d) in enumerate([
 ('Clearance','10,801 bed poses through 30°. The sampled stops retain at least 3.11 mm. The smallest sampled eye-to-bracket gap is about 0.38 mm. Only the listed groups in the sweep file were checked.'),
 ('Passive motion','Ideal swivel demand peaks at 4.29°. A simulated 5° bracket offset raises it to 7.75°. Friction can change how the joint divides motion. Measure breakaway and inspect for contact in both directions.'),
 ('Gantry','At 30° and heading 346°, the existing T-frame feature flags zero centre lift. The warning cleared at −16 mm in that pose. This does not establish nozzle, toolhead, cable or printed-part clearance.'),
 ('Repeatability','Use an independently supported dummy load. Measure reversal play and return height cold and warm, then repeat after cycling. A proposed 0.02 mm repeatability target assumes 0.20 mm layers. No rated load or powered operating range is established.')]):
 y=505+i*64;text(L,y,n,9.8,True,teal);block(133,y,B-97,d,9.5,13,maxrows=4)
link(L,773,'Shoulder screw listing',url(parts[2][1]),9);link(226,773,'694ZZ reference drawing','https://product.minebeamitsumi.com/product/category/bearing/miniature_small/parts/R1140ZZ.html',9);link(R,773,'29V    Motion feature',u['V'],9,True)
ends();c.save()
pdf=PdfReader(str(fout));print('Pages',len(pdf.pages),'links',[len(pg.get('/Annots',[])) for pg in pdf.pages])
