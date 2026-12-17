from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as hx
from reportlab.lib.utils import simpleSplit
from matplotlib import colormaps
import csv
for name,weight in [('R','Regular'),('B','Bold')]:pm.registerFont(TTFont(name,'/usr/share/fonts/noto/NotoSans-'+weight+'.ttf'))
doc=Canvas('../../output/pdf/05 Trident simulation results.pdf',pagesize=(600,810))
doc.setTitle('Trident 250 | Motion, retention and stiffness')
ink='#122F43';teal='#007668';line='#D7E1E5';gray='#485E6C';red='#AE4029'
def tx(x,y,t,size=10,font='R',c=ink,right=False):
 doc.setFillColor(hx(c));doc.setFont(font,size)
 (doc.drawRightString if right else doc.drawString)(x,810-y,t)
def rule(y,c=line):doc.setStrokeColor(hx(c));doc.line(38,810-y,562,810-y)
def block(y,t,size=10.7,space=15.4,c=ink):
 for l in simpleSplit(t,'R',size,524):
  tx(38,y,l,size,'R',c);y+=space
 return y
def h(y,t,c=ink):tx(38,y,t,14,'B',c)
def page(n,tag,title):
 tx(38,34,'TRIDENT   /   250      +      NONPLANAR',9,'B',teal);tx(562,34,tag,9,'B',gray,1)
 rule(46);tx(38,83,title,23,'B')
 rule(766);tx(38,785,'V21 geometry    /    V22 studies    /    12 December 2026',8.6,'R',gray);tx(562,785,f'{n}    /    4',9,'B',teal,1)
def table(y,cols,rows,step=23):
 for j,row in enumerate(rows):
  for i,strg in enumerate(row):
   tx(cols[i],y,strg,9.5 if j else 9,'R' if j and i else 'B',teal if j==0 else red if strg.startswith('−') else ink,i>0)
  rule(y+7);y+=step
 return y
def link(x,y,label,url):
 tx(x,y,label,9,'B',teal)
 doc.linkURL(url,(x,810-y-2,x+pm.stringWidth(label,'B',9),810-y+10),relative=False,thickness=0)
docurl='https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/24a1ef85684aeb0fec443e3a/e/'
page(1,'01    /    FINDINGS','The bed needs stiffer supports and a retainer')
block(112,'Keep the prototype on the bench. The load point moved about 2 mm in the Onshape rear-carriage test. The opposite front ball can lift when a tall print sits near a rear corner. A larger magnet alone leaves the same failure mode.',11,16)
doc.drawImage('view17.png',38,810-463,width=524,height=294.75)
h(493,'How to use the Onshape studies')
link(38,515,'01 Bed motion',docurl+'0ab716a6b8f02eded6d93b41')
block(534,'Double-click Tilt below Import 1. Enter tilt and the direction of the low side in degrees. Set the bed height offset, moving mass, print centre of gravity (CG) and pull per ball. The info message lists Z displacement and inward travel for front left, front right and rear, in that order.',10.4,14.8)
link(38,596,'03 Static - rear at 30 N',docurl+'f731dc37e5c4f4602a991c59')
block(615,'Open Simulation and enable Show results. Select Displacement (mm) and inspect the orange loading shoe. The tip extends beyond it. The displayed deformation can be exaggerated.',10.4,14.8)
h(667,'Reproduce the lift warning',red)
block(689,'Set tilt to 30°, direction to 30°, bed mass to 2 kg and print mass to 1 kg. Enter 100 mm for each print CG field and 1.05 N for pull. The front left margin is −3.04 N. A negative value means that contact cannot be maintained in this model. The displayed pose then becomes hypothetical.',10.4,15)
doc.showPage()
page(2,'02    /    STRUCTURE','The load moves out along a flexible arm')
block(112,'Onshape linear static analysis placed a 30 N downward force on a steel shoe 27.5 mm inward from the rear ball’s level position. The other steel body fixes the guide and nut interfaces. Touching faces are bonded. The 30 N test exceeds the screened static reactions.',10.6,15.5)
doc.drawImage('fe.png',98,810-349,width=404,height=185)
for i in range(250):
 doc.setFillColorRGB(*colormaps['viridis'](i/249)[:3]);doc.rect(90+420*i/250,810-357,1.9,7,fill=1,stroke=0)
tx(90,372,'0 mm',8.7,'R',gray);tx(510,372,'3.75 mm',8.7,'R',gray,1)
tx(38,393,'Independent rear mesh at 30 N. Colour shows displacement magnitude on the undeformed shape.',9,'R',gray)
h(422,'Onshape gave 2.04 mm at the shoe and 4.16 mm at the tip')
block(442,'The reported peak von Mises stress was 2,657 psi (18.3 MPa). Local peaks at the fixture, thin transitions and holes depend on the mesh. No measured material limit or safety factor is available.',10.4,14.8)
h(494,'Independent displacement at the load position, in mm')
table(517,[38,253,399,560],[['Slide from level','Front L','Front R','Rear'],['0 mm','0.44','0.44','0.63'],['12 mm inward','0.79','0.78','1.05'],['27.5 mm inward','1.45','1.45','1.84']],21)
block(615,'A separate linear tetrahedral solve distributed 15 N over each rod seat across 10 mm. The rear result moved from 1.67 to 1.78 to 1.84 mm as the mesh was refined. For a centred 1 kg print, the estimated rear deflection changes from 0.26 mm level to 1.13 mm at 30° rear-low, using the local load and slide position.',10.2,14.5)
block(690,'Both studies use a solid isotropic ASA proxy, E = 1.8 GPa and Poisson ratio 0.35. They omit the stiffening from the tray and rods, heat, creep, infill, layer weakness, fastener compliance and friction. These results describe stiffness only. Measure the assembled slide before assigning a load rating.',10.2,14.5,gray)
doc.showPage()
page(3,'03    /    CONTACT','A corner load can lift the opposite ball')
block(112,'The calculation balances the bed on its three contact points. At 30° with the low side 30° toward the rear from the right, the front left ball needs 4.09 N of downward retention for the rear-right test print. The same print centred keeps all three reactions positive.',10.6,15.5)
h(185,'Smallest contact margin over all low-side directions')
tx(38,205,'1 kg print at X = Y = +100 mm, CG 100 mm above the surface. Values in newtons.',9.8,'R',gray)
table(229,[38,252,411,560],[['Tilt','Without magnets','80 × 10 × 3','60 × 15 × 5'],['0°','2.13','3.23','4.28'],['10°','0.23','1.32','2.34'],['15°','−0.76','0.32','1.32'],['20°','−1.79','−0.72','0.28'],['25°','−2.90','−1.83','−0.78'],['30°','−4.09','−3.03','−1.81']],22)
h(396,'What the magnetic calculation assumes')
block(418,'The magnet face sits 2.65 mm below the ball with the bar seated. The tray allows another 0.25 mm. An ideal high-permeability 12 mm sphere above a uniformly magnetised block gives these estimated pull ranges across the slide travel. The hot case uses the larger gap.',10.4,15)
table(487,[38,360,560],[['Bar / grade','20 °C at 2.65 mm','70 °C at 2.90 mm'],['80 × 10 × 3 mm / N42','1.33 to 1.50 N','1.06 to 1.19 N'],['60 × 15 × 5 mm / N38','2.51 to 2.95 N','2.07 to 2.42 N']],21)
block(566,'The contact margin table uses position-dependent hot pull. Onshape uses an editable constant, initially 1.05 N per ball. Try 2.05 N for the thicker bar. The first nonpositive static samples with the field model occurred at 17° and 21.5° respectively. Neither is a recommended operating limit.',10.4,15)
block(630,'The calculation uses magnetic image charges, remanence of 1.30 and 1.23 T at 20 °C, and an assumed temperature coefficient of −0.12% per °C. It excludes the guide rods, bore, post, saturation and tolerances. Actual pull may differ in either direction. Measure it at the bar temperature.',10.2,14.6,gray)
link(38,720,'N42 product', 'https://supermagneter.no/blokkmagnet-80x10x3-mm-id619')
link(145,720,'N38 product','https://supermagneter.no/blokk-magnet-60-x-15-x-5-mm-id542')
link(250,720,'Grade data','https://hyab.com/Neodym-materialspecifikation.php?lang=en')
link(354,720,'Magnetisable sphere model','https://web.mit.edu/6.013_book/www/chapter11/11.8.html')
doc.showPage()
page(4,'04    /    MOTION','Travel, clearance and bench checks')
h(118,'Geometric sweep')
block(141,'At a fixed 100 mm drop from the reference, 2,161 prescribed poses covered level and 1° to 30° in 1° steps, with headings every 5°. The sampled pairs showed no collisions among the bed, mounts, screws and selected frame components. The smallest ball-to-plastic gap was 0.95 mm.',10.5,15)
block(203,'A finer 0.25° direction sweep gave a maximum 120 mm difference between lift heights. Across the three supports the most outward travel was 11.39 mm, the most inward 27.99 mm. A different Z offset changes end-stop and frame clearance.',10.5,15)
h(267,'Motion with a changing tilt direction')
block(289,'Here the low side circles the bed at 45° per second, one turn every 8 seconds. Static and inertial reactions were solved at 720 positions per turn. The table uses the rear-right load, the hot 2.90 mm gap and a two-rod contact check. Negative margin means at least one contact is predicted to open.',10.4,15)
table(353,[38,252,406,560],[['Tilt','Peak Z speed','80 mm bar','60 mm bar'],['10°','20.1 mm/s','1.29 N','2.31 N'],['20°','39.5 mm/s','−0.80 N','0.21 N'],['30°','57.7 mm/s','−3.15 N','−1.93 N']],21)
block(450,'The moving bed is estimated at 2 kg, with CG 41 mm above the ball plane. The inertia model uses four mass points for the bed and one for the print. It ignores friction, cable drag, starting transients, motor torque, controller limits and compliance. The video shows gravity only.',10.3,15,gray)
h(517,'Before a heated motion test',red)
for y,k,t in [(543,1,'Stiffen the angled support and shorten the bending span. Measure displacement at the ball over its travel with the tray, rods and fasteners fitted.'),(593,2,'Add a positive anti-lift and drop restraint. Use an independently supported cold dummy load to measure pull-off and drag at both ends and in the middle. Repeat on a guarded fixture at temperature.'),(653,3,'Verify the as-built Z blocks, cable routing, end stops and nozzle path. The earlier insulated hotend estimate was about 20.15°. The trimmed front cover crosses the modelled plane at roughly 27.31°. No complete moving print or toolpath was certified.')]:
 tx(38,y,str(k),11,'B',teal)
 for line0 in simpleSplit(t,'R',10.2,499):
  tx(58,y,line0,10.2);y+=14.5
link(38,743,'Onshape linear static simulation guide','https://cad.onshape.com/help/Content/Assembly/simulation.htm')
doc.showPage();doc.save()
