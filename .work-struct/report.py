from pathlib import Path
import os,csv,json,math,ezdxf
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A3,landscape
from pypdf import PdfReader
p=Path(os.environ['REV'])
views=p/'Views'
fout=p/'Carrier and fork review.pdf'
u=json.loads(Path('onshape.txt').read_text())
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
c.setTitle('Trident R2 250 | Y-frame | Load and stiffness review')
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
    text(L+30,30,'TRIDENT R2 250     /     Y-FRAME   /   REVISED JOINTS',8.5,True,mut)
    text(R,30,tag,8.5,True,teal,True)
    text(L,70,headline,23,True,width=B)
    block(L,92,B,sub,10.1,14,maxrows=2)
    hr(806)
    text(L,823,'16 DEC 2026    /    PROTOTYPE    /    DIMENSIONS IN MM',8.1,True,mut)
    text(R,823,f'{n:02d}    /    04',8.5,True,teal,True)
def sub(x,y,s):text(x,y,s,12.25,True)
def table(y,heads,rows,xs,dy=24):
    box(L,y,B,22,ink)
    for x,h in zip(xs,heads):text(x,y+14.6,h,8.15,True,white)
    for i,row in enumerate(rows):
        if i%2==0:box(L,y+22+dy*i,B,dy,'#eff4f6')
        for j,(x,txt)in enumerate(zip(xs,row)):
            text(x,y+22+dy*i+dy/2+3,txt,9.3,j==0,ink if j==0 else mut,width=(xs[j+1] if j+1<len(xs) else R)-x-3)
    hr(y+22+dy*len(rows))
sim=u['B'].split('/e/')[0]+'/e/b1e7a6c90600fc8b4152b046'
asa='https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2024/05/bc8551ef-tds_prusament-asa_2024_en.pdf#page=2'
pla='https://prusament.com/wp-content/uploads/2022/10/PLA_Prusament_TDS_2021_10_EN.pdf#page=2'
pet='https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf#page=2'
al='https://asm.matweb.com/search/SpecificMaterial.asp?bassnum=MA6061T6'
vor='https://docs.vorondesign.com/materials.html'
skf='https://www.skf.com/binaries/pub12/Images/0901d19680154a05-06116_1-EN_tcm_12-122020.pdf#page=46'
header(1,'DESIGN REVIEW','Keep the stops. Trim the carrier.','The orange caps catch the carriage at the rail ends. The four teal projections only served the old side stops. Removing them cleared the sides without changing the four screw positions.')
image(views/'Carrier comparison.png',L,122,B,207,u['B'])
text(75,347,'PREVIOUS    /    42 mm wide',9.2,True,mut)
text(344,347,'REVISED    /    28 mm wide',9.2,True,teal)
sub(L,387,'What changed in the working Y-frame')
for i,(title,s) in enumerate([
('Aluminium carrier','Three identical parts. The 30 × 28 flange keeps the 15 × 20 M3 pattern and both Ø10 bush seats. A 1.25 mm radius blends the housing into the flange. Each part uses 22.2% less metal, saving about 18 g across the bed.'),
('Printed supports','Tapered shoulders widen the front necks. The rear neck now spans the former slot. The top slopes away from the outer rail stop, leaving 2.13 mm minimum sampled clearance. All three forks still have a flat print base.'),
('Hardware to retain','Keep the paired bushes, inner-ball spacers, thrust shims, pins and four carrier screws per station. They guide rotation, set end play or hold the joint in double shear. Keep the small tabs on both orange caps.')]):
 y=416+75*i;text(L,y,title,10,True,teal);block(166,y,B-130,s,9.8,13.6,maxrows=5)
box(L,642,B,105,ochre)
text(L+12,665,'Build decision    /    prototype one rear station first',11.2,True,red)
block(L+12,685,B-24,'The rear printed fork still dominates local compliance. Check its movement hot, including under load reversals. The complete machine has no established safe payload from these tests. Use the 5B Y-frame study and keep the installed printer unchanged until the joint is verified.',9.8,14,red,4)
link(L,780,'5B   View the complete lift',u['B']);link(R,780,'5G   Inspect the Onshape test',sim,10,True)
c.showPage()
header(2,'WEIGHT AND REACTIONS','What the print adds','The Y-frame motion feature permits 200 mm of level Z travel, from −110 to +90 mm. A 250 × 250 × 200 mm rectangular envelope holds 12.5 litres. Actual printable height may be lower.')
sub(L,143,'Estimated empty moving mass    /    3.64 kg')
block(L,164,B,'The CAD volume estimate gives 3.10 kg at the joints plus 0.54 kg of forks and Z hardware carried directly by the drives. The estimate uses 250 bodies, assumed densities and solid printed shapes. Weigh the assembly to replace this estimate. Flexible cables and adhesive are omitted.',9.9,14,maxrows=4)
table(224,['PRINT ALONE','ASA','PLA','PETG','WITH LIFT¹'],[
('125 × 100 × 80 box, 25% infill','0.33 kg','0.38 kg','0.39 kg','4.03 kg'),
('25% of 12.5 L as polymer','3.34 kg','3.88 kg','3.97 kg','7.60 kg'),
('Full box, 25% infill + shell','3.70 kg','4.28 kg','4.39 kg','8.02 kg'),
('Full envelope, solid','13.38 kg','15.50 kg','15.88 kg','19.51 kg')],[43,246,315,389,470],25)
block(L,365,B,'¹ PETG plus all moving hardware. Both box examples use 1.6 mm walls and 1 mm top and bottom skins. The remaining interior is 25% material. No measured average print is available. The upper bound here covers these three polymers only.',9.3,13,maxrows=4)
block(L,417,B,'For comparison, a stock 250 mm cube holds 15.625 L. At 25% material that is 4.96 kg of PETG, or 19.84 kg solid. The extra 50 mm of Z travel is outside the current lift settings.',9.5,13.2,maxrows=3)
link(L,466,'Voron stock sizes','https://docs.vorondesign.com/build/electrical/trident_gantry_wires.html',9)
for x,l,v in [(185,'ASA 1.07',asa),(294,'PLA 1.24',pla),(400,'PETG 1.27 g/cm³',pet)]:link(x,466,l,v,9)
hr(482);sub(L,506,'Loads concentrate at the rear support')
table(524,['CENTRED PETG','LEVEL','10°','20°','30°'],[
('Largest joint force, 25% box','33.76 N','41.52 N','46.31 N','48.14 N'),
('Largest joint force, solid','85.51 N','110.42 N','127.16 N','133.72 N'),
('Lowest vertical force, 25% box','19.79 N','10.93 N','2.05 N','−5.13 N')],[44,252,325,399,480],22)
block(L,633,B,'The model balances forces and moments at three ideal pivots. Each frictionless slide transmits no force along its own rail. The table shows extremes over 360 headings at each nonzero angle. Print mass acts at half height. All carried hardware uses the level centre of mass in bed coordinates.',9.7,13.6,maxrows=4)
box(L,701,B,81,ochre)
block(L+12,721,B-24,'Negative force means the joint must hold the bed down. It can reverse clearance in the joint. The tall tilted boxes are hypothetical load cases. Nozzle, frame and part clearance may prevent those poses. Never treat the solid-box mass as a rated payload.',9.7,13.8,red,4)
c.showPage()
header(3,'ONSHAPE   /   LINEAR STATIC','Four loads on the new carrier','The 5G assembly isolates the revised carrier, a fixed support and a test mandrel. The mandrel represents the offset from the pin centre to the bushings. These fixture parts stay out of the BOM.')
image(views/'Onshape Load.jpg',L,123,B,241,sim)
link(L,383,'Open the four load cases in Onshape',sim,9.7)
table(401,['CASE','PRESSURE','FORCE','PEAK MOVEMENT'],[
('Level, full box at 25% infill','0.3376 MPa','33.76 N','0.03685 mm'),
('Level, solid PETG','0.8551 MPa','85.51 N','0.09335 mm'),
('Reference comparison','1.0000 MPa','100 N','0.109 mm'),
('Equivalent force only','1.3400 MPa','134 N','0.146 mm')],[44,236,339,425],23)
sub(L,547,'Read the displacement at the mandrel')
block(L,569,B,'Each case pulls upward on the 10 × 10 mm face with the same lever arm of 42.5 mm. The maximum includes bending of the test mandrel. The 134 N case reproduces a force magnitude only. It does not recreate the tilted joint or its force direction.',9.8,13.6,maxrows=4)
block(L,631,B,'Onshape used its 6061 aluminium library material for all three test bodies, a fixed top block and bonded touching faces. At 100 N the solver reported a local fixture peak of 19,990 psi (about 138 MPa). The legend clips the colour range below that peak. Contact-edge peaks depend on the idealised bond and mesh.',9.8,13.6,maxrows=5)
block(L,707,B,'The bench excludes screw preload, bearing clearance, friction, thermal effects and the actual steel shoulder screw. Its results cannot establish a safety factor for the printer. A separate local analysis on page 4 estimates movement of the carrier alone.',9.7,13.6,maxrows=4)
link(L,783,'Onshape solver assumptions','https://cad.onshape.com/help/Content/Assembly/simulation.htm',9.3)
link(R,783,'6061 reference values',al,9.3,True)
c.showPage()
header(4,'LOCAL   /   COMPONENT TESTS','The rear fork still sets the limit','Local tetrahedral finite-element models compare shapes at equal load. The rear fork moved 36.4% less after reinforcement. Its remaining flex matters for layer height.')
image(views/'Fork displacement.png',L,117,B,223)
table(345,['COMPONENT','LOAD','ORIGINAL','REVISED'],[
('Front fork, pin load','100 N','0.279 mm','0.259 mm'),
('Rear fork, pin load','100 N','1.167 mm','0.742 mm'),
('Aluminium carrier, bush bands','100 N','0.00333 mm','0.00312 mm'),
('Rail cap, both tabs / one tab','10 N','—','0.0066 / 0.0164 mm'),
('Hub, isolated rear couple','6.25 N·m','—','0.323 mm')],[43,234,330,433],21)
block(L,493,B,'Maximum movement in each isolated test. The model treats the print as solid isotropic ASA at 1.6 GPa and the carrier and hub as aluminium at 68.9 GPa. The guide patch restrains horizontal movement. The T8 flange supports the fork vertically. Real infill, heat, layer direction and creep can change these results.',9.45,13.2,maxrows=5)
block(L,557,B,'For a centred 25% PETG box, the estimated change in vertical pin movement from the empty bed is 0.127 mm at the rear and about 0.024 mm at each front fork. This suggests roughly 0.10 mm differential movement from the forks alone. Joint play and other parts can add error.',9.45,13.2,maxrows=4)
sub(L,631,'Before committing to three printed forks')
block(L,653,B,'Support the plate independently. Measure at the rear pin and plate with a dial indicator, first cold and then after a heat soak at operating temperature. Add known loads gradually, unload and reverse tilt. Check deflection, permanent set and return error against the intended layer height. If movement is excessive, prioritise a metal rear support.',9.45,13.2,maxrows=5)
block(L,726,B,'Confirm the vendor permits transverse loading of the rod-end shank. Verify insert retention, pin clamp, cap overlap, shaft play and Z drive margins. The 10,801-position sweep checks selected geometry only.',9.45,13.2,maxrows=4)
link(L,783,'Voron materials',vor,9.3);link(217,783,'ASA specimen data',asa,9.3);link(R,783,'SKF rod-end load guidance',skf,9.3,True)
c.showPage();c.save()
