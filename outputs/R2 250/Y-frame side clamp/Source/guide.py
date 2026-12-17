from pathlib import Path
import os,csv,json,math,ezdxf
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A3,landscape
from pypdf import PdfReader
p=Path(__file__).resolve().parent.parent
views=p/'Views'
fout=p/'5E Y-frame - cut and layout guide.pdf'
u=json.loads((p/'Source/onshape.txt').read_text())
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
refs=json.loads((p/'Source/onshape.txt').read_text())
c=Canvas(str(fout),pagesize=A4,pageCompression=1)
c.setTitle('Trident R2 250 | Y-frame | Square-cut layout and assembly')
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
def header(n,tag,headline,sub):
    box(L,25,20,5,teal)
    text(L+30,30,'TRIDENT R2 250     /     Y-FRAME   /   SIDE CLAMP',8.5,True,mut)
    text(R,30,tag,8.5,True,teal,True)
    text(L,70,headline,23,True,width=B)
    block(L,92,B,sub,10.1,14,maxrows=2)
    hr(806)
    text(L,823,'16 DEC 2026    /    PROTOTYPE    /    DIMENSIONS IN MM',8.1,True,mut)
    text(R,823,f'{n:02d}    /    11',8.5,True,teal,True)
def sub(x,y,s):text(x,y,s,12.25,True)
def table(y,heads,rows,xs,dy=24):
    box(L,y,B,22,ink)
    for x,h in zip(xs,heads):text(x,y+14.6,h,8.15,True,white)
    for i,row in enumerate(rows):
        if i%2==0:box(L,y+22+dy*i,B,dy,'#eff4f6')
        for j,(x,txt)in enumerate(zip(xs,row)):
            text(x,y+22+dy*i+dy/2+3,txt,9.3,j==0,ink if j==0 else mut,width=(xs[j+1] if j+1<len(xs) else R)-x-3)
    hr(y+22+dy*len(rows))
header(1,'ASSEMBLY','Y-frame with a side-clamping hub','One aluminium hub grips three square-cut arms. The 100 mm MGN12C guides attach below. See page 8 for the hub and pages 9–11 for the strength checks.')
image(views/'Rails and stops.png',L,121,B,320,u['A'])
link(L,465,'5A   Inspect the frame',u['A'],9.8)
link(217,465,'5B   Change the bed tilt',u['B'],9.8)
link(R,465,'5C   Exploded view',u['C'],9.8,True)
sub(L,503,'Cut list for one 500 mm length of 2020 aluminium')
table(520,['LOCATION','QTY','FINISHED LENGTH','POSITION IN PLAN'],[
 ('Left and right front','2','155 each','35.31° from the front edge, mirrored'),
 ('Rear','1','125','Along the centreline, toward the back')],[44,184,241,365],26)
block(L,618,B,'Use the same HFS5-compatible 20 × 20 profile with 6 mm slots as the R2. All ends are square. Total finished length is 435 mm, leaving 65 mm for saw cuts, cleanup and offcut. The two angled arms lie flat in the plane of the bed.',10,14,maxrows=3)
box(L,683,B,97,wash)
text(L+12,705,'Set the layout before tightening',11.5,True,teal)
block(L+12,727,B-24,'Start all three inner ends 15 mm from the centre of the hub hole, measured along each arm. Use the A3 template on page 5 or the overlapping A4 templates on pages 6 and 7. Set the mounting centres on the template, then verify the actual heated plate fits without forcing any bolt.',10,14,maxrows=4)
c.showPage()
header(2,'POSITIONING','Use the outer end as the datum','Measure each distance inward from the square end farthest from the hub. The two front arms are mirror images. The 35.31° angle describes the support layout when looking down on the bed.')
image(views/'Bed.png',L,124,278,248,u['B'])
sub(331,143,'Mounting triangle')
block(331,164,224,'The front bed holes are 240 mm apart. The rear hole is 205 mm behind the front pair, on their midline. Keep the three existing bed holes.',9.7,13.6,maxrows=5)
sub(331,249,'Height stack')
block(331,270,224,'The Y-frame sits 16 mm lower than the old T. Three 24 mm spacers replace the original 8 mm ones. This holds the V4 rail face and plate at their old heights.',9.7,13.6,maxrows=5)
text(331,352,'Guide and carriage on the underside.',9.2,True,mut)
table(390,['FROM OUTER END','FRONT EACH','REAR','FACE'],[
('Bed screw centre','22.95','20.00','Top slot'),
('Near end of 100 mm rail','9.45','16.00','Bottom slot'),
('First rail screw centre','21.95','28.50','Then repeat at 25 mm pitch'),
('Stop screw centres','5.05 and 113.85','11.60 and 120.40','Bottom slot, see page 3'),
('Two hub screws','117 and 144','99 and 115','Top slot')],[43,203,321,425],24)
sub(L,563,'Print six rail stops')
block(L,584,378,'Place the flat face on the print bed with the screw recess up. Use one M3 × 8 button screw and one M3 slot nut per cap. Keep the four rail screws recessed in the rail. The notched side of each cap faces its rail end.',9.8,13.6,maxrows=4)
image(views/'Rail stop.png',433,547,123,101)
box(L,659,B,118,ochre)
text(L+12,680,'Orient the slot nuts before fitting the rail',10.7,True,red)
block(L+12,700,B-24,'Use the R2 M3 slot nuts with the off-centre hole. Point the long end of each cap nut toward the rail. Point the long end of each outermost rail nut toward the middle of that rail. Check that the nuts sit fully inside the profile and the screws clamp without bottoming out. Nominal clearance at the rear inner nut is 0.6 mm.',9.75,13.8,red,5)
c.showPage()
header(3,'ASSEMBLY AND CLEARANCE','Fit one rail before printing the set','The orange stops bolt directly into the slot beyond each end of the guide. Their short sides straddle the rail. They retain the carriage when handling the bed and should stay clear during printing.')
image(views/'Rail caps.png',L,116,B,229,u['C'])

link(45,371,'5C   Exploded frame',u['C'],9.5)
link(329,371,'5B   Bed at 20°',u['B'],9.5)
for i,(name,paragraph) in enumerate([
('01    Load the slots','Slide in all top, side and bottom nuts before closing the assembly. Face the short arm rearward. Use six top and three side M5 × 12 buttons with washers. See page 8.'),
('02    Fit each guide','Place each rail on its slot centreline. Move the carriage to reach the screw heads. Use four M3 × 8 screws per rail and check free travel. Keep the blocks captured while fitting.'),
('03    Add stops','Centre each stop on the rail with a 0.15 mm end gap. Check both tabs catch the block before it runs off. The model leaves just 0.66 mm of rail at contact. Check the real block, seals and screw heads.'),
('04    Fit the rear bar','Keep both M5 × 18 bar screws. Fit the short stay directly to the left slot with two M5 × 12 buttons at 23.8 and 51.3 mm from the rear end. Omit the two spacers. See page 4.')]):
    y=408+64*i;text(L,y,name,9.7,True,teal);block(161,y,B-125,paragraph,9.6,13.5,maxrows=4)
hr(664)
sub(L,688,'Limits of the check')
block(L,711,B,'The selected parts cleared 10,801 simulated poses with tilt up to 30° at zero centre lift. The minimum calculated gap to a stop was 1.85 mm. This excludes the moving cable loop, probe lead, nozzle, part and full machine travel. Support the bed and check retention and fork clearance by hand with power off. Avoid driving the carriage into a stop. A powered impact could break the printed cap.',9.7,13.7,maxrows=5)
link(L,783,'5D   Onshape motion feature',u['D'],9.4);link(R,783,'Earlier V4 reference','https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/33d4c64f7f2d9aa1e26e69d9',9.4,True)
c.showPage()
header(4,'CABLE ROUTING','One short stay and a single tie','The bed-side print holds the sleeve exit. At the bend, a 2.5 mm tie runs through the rear fork. The original moving saddle, its two spacers and both long guide screws are removed.')
h='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/cf292bfc48266ee7e7ce3427'
image(views/'Stay3.png',L,128,255,165,h)
image(views/'Anchor2.png',L+267,128,255,165,h)
text(L,312,'01   Bed stay   /   44.5 mm',10.5,True,teal)
text(L+267,312,'02   Fork tie   /   2.5 mm',10.5,True,teal)
block(L,333,247,'Fasten the flat face against the 2020. Use the two existing slot nuts on 27.5 mm centres. Fit the M5 × 12 buttons before securing the wires. A straight long key hits the rear cradle. Try a short key or a ball end at 5° for access.',9.6,13.8,maxrows=6)
block(L+267,333,253,'Thread the tie through the diagonal slot from the side to the underside. Place the sleeve in the shallow relief. Keep the lock below the edge, clear of the guide. Do not crush the sleeve. Trim the tail flush.',9.6,13.8,maxrows=6)
image(views/'Joint.png',L,432,255,168,h)
sub(L+267,454,'Rear guide attachment')
block(L+267,477,251,'The extended rear pad seats all four M3 × 10 buttons. Check that the screws engage the actual slider without bottoming. The model leaves about 1.3 mm to the rear panel. Confirm the gap on the assembled printer.',9.7,14,maxrows=6)
link(L+267,592,'5H   Inspect the assembled routing',h,9.5)
box(L,634,B,130,ochre)
text(L+12,655,'Dry-fit with the power disconnected',11.2,True,red)
block(L+12,678,B-24,'Remove print supports from the tie passage, rear T8 pocket and pin ears. Check the tie feeds freely. Route the two probe wires over the rail, away from the M5 heads. Support the bed and check every bend, including the fixed return, at both ends of travel. The model represents an Ø8.5 mm sleeve. Confirm actual bend limits, retention and heat resistance before service.',9.7,14,red,6)
c.showPage()
# Full-scale templates. Draw in mm at the page level, centre of the bed as origin.
def line(x1,y1,x2,y2,colour=ink,lw=.25):
    c.setStrokeColor(C(colour));c.setLineWidth(lw);c.line(x1,y1,x2,y2)
def label(x,y,s,size=3.4,b=False,col=ink,align=0):
    c.setFillColor(C(col));c.setFont('B' if b else 'N',size)
    [c.drawString,c.drawCentredString,c.drawRightString][align](x,y,s)
def plus(x,y,span=3,col=ink):
    line(x-span,y,x+span,y,col,.22);line(x,y-span,x,y+span,col,.22)
def circle(x,y,r,col=ink,weight=.3):
    c.setLineWidth(weight);c.setStrokeColor(C(col));c.circle(x,y,r,stroke=1,fill=0)
def layout(mode):
    a3=mode==0
    c.setPageSize(landscape(A3) if a3 else A4);c.saveState();c.scale(mm,mm)
    x=(210,184,26)[mode];yy=128
    c.translate(x,yy)
    if mode:
        crop=c.beginPath();crop.rect(9-x,9-yy,192,279);c.clipPath(crop,stroke=0,fill=0)
    # Centre marks used for aligning the two halves
    for y in (81,-68):
        circle(0,y,4,mut,.22);plus(0,y,7,mut)
    for th,L,D in [(215.31121344,155,math.hypot(120,85)),(-35.31121344,155,math.hypot(120,85)),(90,125,120)]:
        c.saveState();c.rotate(th)
        c.setStrokeColor(C(ink));c.setLineWidth(.32);c.rect(15,-10,L,20,stroke=1,fill=0)
        c.saveState();c.setDash(4,1.7);line(0,0,L+18,0,mut,.17);c.restoreState()
        for j in (25,41) if L==125 else (26,53):
            circle(j,0,2.75,teal);plus(j,0,3.7,teal)
        circle(D,0,5,red,.26);circle(D,0,1.7,red,.22);plus(D,0,7,red)
        if th>180 or th==90:
            c.saveState();c.translate(99 if L==155 else 69,0);c.rotate(180);label(0,4.0,str(L)+' mm',3.4,True,ink,1);c.restoreState()
        else:label(99,4.0,str(L)+' mm',3.4,True,ink,1)
        c.restoreState()
    # Use the top face as an alignment reference
    dxf=ezdxf.readfile(p/'Source/Template reference.dxf')
    c.setLineWidth(.32);c.setStrokeColor(C(teal))
    for e in dxf.modelspace():
        if e.dxftype()=='LINE':line(e.dxf.start.x,e.dxf.start.y,e.dxf.end.x,e.dxf.end.y,teal,.32)
        elif e.dxftype()=='ARC':
            pts=list(e.flattening(.012));q=c.beginPath();q.moveTo(pts[0].x,pts[0].y)
            for a in pts[1:]:q.lineTo(a.x,a.y)
            c.drawPath(q,stroke=1,fill=0)
    circle(0,0,6,teal);plus(0,0,5,teal)
    for sign in (-1,1):
        c.saveState();c.setDash(1.5,1.2);line(sign*120,-85,sign*120,-111,mut,.18);c.restoreState()
    line(-120,-109,120,-109,mut,.22)
    for xx in [-120,120]:line(xx-1.5,-110.5,xx+1.5,-107.5,mut,.22)
    if a3:label(0,-115,'240 mm between front mounting centres',3.45,True,mut,1)
    for side in [-1,1]:
        if side==-1 and mode==2 or side==1 and mode==1:continue
        x1,x2=(-164,-64)if side<0 else (64,164)
        if a3 and side==1:
            label(x1,141,'R2   /   CHECK DIMENSIONS',3.1,True,teal)
            label(x1,130,'Check the fit',6.4,True)
            label(x1,118,'Distances from each outer end to the bed screw',3.4,True)
            label(x1,108,'Front arms     22.95 mm each',3.5)
            label(x1,100,'Rear arm          20.00 mm',3.5)
            line(x1,92,x2,92,'#9ab2b7')
            label(x1,80,'Mounting triangle',3.6,True)
            label(x1,70,'240 mm across the front pair',3.5)
            label(x1,61,'205 mm from the front line to the rear centre',3.5)
            label(x1,52,'120 mm from hub centre to rear mount',3.5)
            label(x1,36,'The hub is on the top slots. Fit the linear rails',3.4,False,mut)
            label(x1,29,'to the bottom slots. Both front bars are identical.',3.4,False,mut)
            label(x1,18,'05    /    11      •      16 DEC 2026',3.1,True,teal)
            continue
        label(x1,141,'R2   /   Y-FRAME     •     '+('TOP VIEW' if a3 else 'LEFT HALF' if side<0 else 'RIGHT HALF'),3.0,True,teal)
        label(x1,130,'Square-cut layout',6.4,True)
        label(x1,121,'A3 landscape   /   actual size' if a3 else 'A4   /   actual size   /   align both targets',3.65,False,mut)
        label(x1,110,'Print at 100%. Check this line measures 100 mm.',3.4)
        line(x1,102,x2,102,ink,.45)
        for j in range(11):
            tick=3 if j%5==0 else 1.6;line(x1+10*j,102-tick,x1+10*j,102+tick,ink,.3)
        label(x1,90,'Front arms',3.55,True);label(x1+28,90,'155 mm at 35.31° to the front edge',3.25)
        label(x1,82,'Rear arm',3.55,True);label(x1+28,82,'125 mm on the centreline',3.25)
        label(x1,74,'Inner ends',3.55,True);label(x1+28,74,'15 mm from centre along each axis',3.25)
        line(x1,67,x2,67,'#9ab2b7')
        label(x1,58,'Black   /   20 × 20 profile outline',3.4,True)
        label(x1,50,'Teal   /   hub and M5 hole centres',3.4,True,teal)
        label(x1,42,'Brown   /   24 mm spacer centres',3.4,True,red)
        label(x1,29,'Rear is up. Set the profiles flat, then align the hub.',3.35,False,mut)
        label(x1,22,'Align to the existing holes. Do not drill the bed.',3.35,False,mut)
        if not a3:label(x1,-115,'240 mm between the two front mounting centres',3.35,True,mut)
        label(side*126,-54,'FRONT LEFT' if side<0 else 'FRONT RIGHT',2.95,True,red,1)
    label(0,147,'REAR',3.3,True,red,1)
    c.restoreState();c.showPage()
for i in range(3):layout(i)
c.setPageSize(A4)
j=h.rsplit('/',1)[0]+'/7502569fbf999146dbcbd62d'
k=h.rsplit('/',1)[0]+'/2ae46e7f4ccfd71ca12e2a6e'
header(8,'HUB ASSEMBLY','One machined hub, three side bolts','Each arm seats against the roof and the drilled wall of its channel. The opposite side has 0.35 mm nominal clearance. The three 2020 lengths and the six top bolt locations stay the same.')
image(views/'Y clamp.png',L,128,248,183,u['A'])
image(views/'Clamp assembly.png',L+261,128,262,183,u['C'])
text(L,327,'Underside   /   6 mm web, 17 mm walls',9.4,True,teal)
text(L+264,327,'Side screws   /   profiles cut short for clarity',9.4,True,teal)
table(347,['M5 CENTRES FROM OUTER END','TWO ON TOP','ONE ON SIDE','SIDE LOCATION'],[
('Front left and front right','117 and 144','132','Mirrored, see 5A'),
('Rear','99 and 115','107','Printer right')],[44,232,334,433],25)
block(L,445,B,'The side axes sit 10 mm below the top of the profile. Use the Ø5.5 clearance holes in the hub. All nine screws engage M5 nuts in the existing 6 mm slots. No drilling in the profile is required.',10,14,maxrows=3)
sub(L,503,'Assembly sequence')
for i,(name,s) in enumerate([
('01    Check the stock','Use machined 6061-T6 for the prototype. Check the actual profile width, inside corner relief and seating faces before cutting all three channels. Refer to Hub.step.'),
('02    Start the bolts','Load three M5 slot nuts per arm. Fit nine M5 × 12 buttons, each with a 1 mm thick, Ø10 washer. Check thread engagement and make sure no screw bottoms out.'),
('03    Align the frame','Seat each rail profile against the top face. Snug the side screw into its slot nut. Check the mounting triangle, then tighten progressively to the hardware supplier’s specification.')]):
    y=530+i*53;text(L,y,name,9.6,True,teal);block(160,y,B-124,s,9.45,12.8,maxrows=4)
box(L,692,B,83,wash)
text(L+12,713,'Check the tightest clearances on the real build',10.6,True,teal)
block(L+12,733,B-24,'Nominal CAD gaps are 1.14 mm at the rear wiring holder, 1.60 mm at the accessory bar and 3.42 mm to each inner stop. Confirm the washer is fully supported and each screw is accessible.',9.55,13,maxrows=3)
link(L,795,'5A   Installed frame',u['A'],9);link(R,795,'5C   Exploded hardware',u['C'],9,True)
c.showPage()
header(9,'ONSHAPE SIMULATION','Bending the hub at equal load','In Onshape, open 5K and choose the case in Simulation. Each run loads one fixture. A is the existing flat plate on the left. B is the revised side clamp on the right.')
image(views/'Onshape Sides.jpg',L,123,B,256,k)
link(L,398,'5J   Fixture geometry',j,9.8);link(R,398,'5K   Native simulation cases',k,9.8,True)
table(418,['DESIGN','PAD FORCE','MOMENT','MAX. TRAVEL','PEAK VON MISES'],[
('A   Flat plate','100 N','10.0 N·m','0.6970 mm','776 MPa *'),
('B   Side clamp','100 N','10.0 N·m','0.0367 mm','43.8 MPa'),
('B   Side clamp','48 N','4.8 N·m','0.0176 mm','21.0 MPa'),
('B   Side clamp','134 N','13.4 N·m','0.0492 mm','58.7 MPa')],[44,171,258,347,454],23)
block(L,554,B,'* The flat plate has a local peak above the material yield range near a constrained edge. Linear elasticity is unreliable there. Use the numerical maxima from each case because Onshape can clip the colour scale.',9.4,13,mut,4)
sub(L,614,'What the fixture measures')
block(L,635,B,'Both front bars form a fixed support. Pressure acts down on a 10 × 10 mm rear pad, 100 mm from centre. The 6061 bars use contact lands in place of the detailed extrusion. Onshape bonds touching faces. There is no preload, slip, opening, heat or fatigue in this model.',9.8,13.7,maxrows=4)
box(L,700,B,77,wash)
text(L+12,721,'94.7% less pad movement at 100 N',11,True,teal)
block(L+12,741,B-24,'The test favours the deeper side walls. The fixture displacement includes the rear bar. Bed surface accuracy and payload capacity still depend on the assembled machine.',9.5,13,maxrows=3)
link(L,795,'Onshape simulation assumptions','https://cad.onshape.com/help/Content/Assembly/simulation.htm',9)
link(R,795,'6061-T6 material reference','https://asm.matweb.com/search/SpecificMaterial.asp?bassnum=MA6061T6',9,True)
c.showPage()
header(10,'SECOND MODEL','How much does the joint matter?','A second calculation loads only the six top bolt locations. This tests how the channel shape affects bending when the model gives the new side screws no credit.')
image(views/'Flat.png',L,128,248,154)
image(views/'Y clamp.png',L+263,128,255,154)
text(L+11,299,'A   /   61 g bare',10,True,teal)
text(L+276,299,'B   /   177 g bare',10,True,teal)
block(L,328,B,'The local tetrahedral model fixes four Ø11 mm bearing regions at the front. Two distributed rear forces give 100 N net downward and 10 N·m of bending. The table shows equivalent movement from external work divided by 100 N. Stress is the volume-weighted 99th percentile.',9.7,13.6,maxrows=4)
table(387,['MESH SIZE','A MOVEMENT','B MOVEMENT','A STRESS','B STRESS'],[
 (str(size)+' mm',*[f'{item["work_Nmm"]/100:.3f} mm' for item in row],*[f'{item["vm99_MPa"]:.1f} MPa' for item in row])
 for size in (1.65,1.2,.95)
 for row in [[json.loads((p/'Checks'/f'hub{q}-base-{size}.json').read_text())for q in 'AB']]], [44,148,268,388,478],24)
sub(L,516,'Both support assumptions favour the clamp')
block(L,537,B,'At the finest mesh the clamp reduces equivalent movement by 86.4%. The mesh still affects the local peak stress, especially near the roots of the channels. Neither model establishes a failure load or a safety factor. The independent model uses E = 68.9 GPa and Poisson’s ratio 0.33.',9.8,13.7,maxrows=4)
sub(L,614,'Where to measure on the prototype')
block(L,635,B,'Support the frame at its normal mounting points. With the drives isolated, use a dial indicator to compare the hub and the end of each arm. Increase load gradually within verified component limits. Repeat after unloading. Check for residual movement and witness marks shifting at the joints.',9.75,13.5,maxrows=4)
box(L,702,B,76,ochre)
text(L+12,723,'The material matters',10.7,True,red)
block(L+12,743,B-24,'The new hub and hardware add about 132 g. The simulations assume aluminium. A printed hub would need separate tests for layer strength, clamp relaxation and creep at temperature.',9.55,13,red,3)
c.showPage()
header(11,'PRINT LOADS','What a large print adds','Gravity estimates for a 250 × 250 × 200 mm example envelope. The 256 CAD bodies give about 3.22 kg carried by the joints and 3.81 kg moving in total, before the print. Weigh the actual build.')
table(135,['CENTRED PETG PRINT','PRINT MASS','MOVING TOTAL','LEVEL *','30° TILT *'],[
('Empty bed','0 kg','3.81 kg','14.5 N','19.2 N'),
('125 × 100 × 80 at 25%','0.39 kg','4.21 kg','16.3 N','21.7 N'),
('Full envelope at 25%','4.39 kg','8.20 kg','34.3 N','48.8 N'),
('Full envelope, solid','15.88 kg','19.69 kg','86.0 N','134.2 N')],[44,214,313,424,494],26)
block(L,285,B,'* Largest reaction magnitude at one support, across headings in 1° steps. The calculation uses ideal joints and free sliding, with 1.27 g/cm³ PETG, 1.6 mm walls and 1 mm top and bottom skins on the 25% examples. The actual part and slicer determine the mass.',9.7,13.7,maxrows=4)
sub(L,362,'Use the forces as a scale for comparison')
block(L,384,B,'The rear support carries the largest resultant in these examples. The 48 and 134 N cases are round test values applied to the bench. A support reaction is different from the internal load at the hub. A solid fill of the whole box is a theoretical bound for that material and volume.',9.8,13.7,maxrows=4)
image(views/'Onshape Stress B48.jpg',L,449,B,238,k)
box(L,704,B,80,ochre)
text(L+12,725,'Check retention as well as stiffness',10.8,True,red)
block(L+12,745,B-24,'At 30° the full 25% example can pull up at one support by about 5 N. The solid example reaches 23 N of uplift. Verify the complete captive joint and bed mounting before attempting large tilts.',9.6,13.2,red,3)
c.showPage()

c.save()
pout=PdfReader(str(fout));print('count',len(pout.pages),[tuple(round(float(a)/mm,1)for a in q.mediabox[2:])for q in pout.pages])
