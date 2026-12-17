from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader,simpleSplit
from html import escape
from base64 import b64encode
import json,os
from PIL import Image
out=Path('../outputs/Hotend-guide')
md=json.load(open('metadata.json'));links=md['links'];photos=md['photos']
links.update(guide='https://github.com/VoronDesign/voron-downdraft/blob/main/HARDWARE_COMPATIBILITY_LIST.md',forum='https://forum.vorondesign.com/threads/some-help-to-know-what-for-a-ldo-kit-i-bought.926/',ldo='https://ldomotion.com/products/e3d-revo-voron-ldo-edition',dhf='https://github.com/Phaetus/Dragon-HF',flow='https://e3d-online.com/pages/revo-support-volumetric-flow-rates',revo='https://e3d-online.com/products/revo-high-flow-packs',chubemain='https://www.chubehotends.com/',vz='https://docs.vzbot.org/goliath',custom='https://github.com/Phaetus/Rapido-X',recent='https://www.reddit.com/r/VORONDesign/comments/1vkrsax/choosing_hotend_for_dragonburner_8_dragonrapido/',project='https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/7210323b74c25c9d6e0d690d/e/2841e0ff091a1883019e26ca')
photos.update(json.load(open('otherimages.json')))
entries=[
('rapido','Phaetus','Rapido 2 Plus','MID / HIGH   ·   RAPID / D.UHF','The blue HF version shown is the shorter option. The black UHF needs more room. Both use a PT1000 sensor. Check the second-generation CAD before reusing the first-generation mount.','HF and UHF family','Established'),
('revo','E3D','Revo Voron + High Flow','LOW   ·   REVO','A good first trial for the existing fan position. Pair the Voron coldside with the 60 W HF pack. The LDO photo shows the Revo platform with its standard nozzle.','Quick nozzle changes','Established'),
('dhf','Phaetus','Dragon HF','LOW   ·   DRGN','An established compact reference. The supplied CAD in our model reaches 12.34° with its sock. The sock extension limits tilt. The body clears the plate when turned forward.','V18 project CAD render','Established'),
('chube','Luke’s Laboratory','Chube Compact','LOW   ·   CHBC','A 33 mm melt zone before the V6 nozzle. Our model reaches 15.90° with the sock. Allow space for wires at the rear where the cartridge gap measures only 0.41 mm.','Compact high-flow candidate','Specialist'),
('tz','Trianglelab','TZ-V6 2.0','LOW   ·   TZV6.2','The Bambu-style option with explicit DownDraft support when fitted with a V6 nozzle. Check the exact nozzle and tip height before assuming it matches the current Bambu stack.','Bambu-style comparison','Specialist'),
('ace','Trianglelab','Dragon ACE','MID / HIGH   ·   D.ACE / D.ACM','The standard ACE uses the middle fan. The melt-zone extender needs the high front. Trianglelab’s 74 mm³/s figure used the extender, PETG and a 1.2 mm nozzle.','Two hot-side lengths','Specialist'),
('flux','Mellow','NF FluxHeat','CUSTOM   ·   CHECK MOUNT','Mellow rates this P1P/P1S upgrade at 35 mm³/s with a 96 W heater and V6 nozzle support. Check the pilot, screw pattern and fitted sock against the Bambu backplate.','Closest Mellow concept to inspect','Specialist'),
('rx','Phaetus','Rapido X','HIGH   ·   RAP X','A candidate for the highest flow demands. Phaetus advertises up to 100 mm³/s. The mounting holes differ from Rapido 1 and 2. Start with the dedicated RAP X part and vendor CAD.','Liber high-flow module','High flow'),
('goliath','Mellow × VzBoT','Goliath V2','HIGH   ·   GOLIATH FAMILY','Consider the air-cooled version on the right. The water-cooled version on the left adds plumbing. Check the V2 body against the Goliath mount and the 4010 ducts.','Air and water versions','High flow'),
('r2f','Phaetus','Rapido 2F','CHECK   ·   UHF GEOMETRY','For abrasive filaments. Phaetus lists up to 36 mm³/s and a wear-resistant heatbreak. DownDraft lists generic Rapido UHF. Verify the exact 2F seat, leads and tip.','Wear-focused UHF','High flow'),
('slice','Slice Engineering','Mosquito Magnum','CUSTOM   ·   CHECK MOUNT','Bondtech sells this hotend from Slice Engineering. The stock DownDraft list has no named Mosquito seat. Budget for a custom adapter if you want to model it.','Available via Bondtech','Specialist'),
('sun','Mellow','FluxHeat Sunrise V1.3','CUSTOM   ·   EXTRUDER KIT','Mellow quotes 40+ mm³/s for this combined extruder and hotend. It replaces the drive system too. Skip it if you want to retain the Nebula and compare only hotends.','Entire drive assembly','Kit'),
('belt','E3D','Revo Belt & Non Planar','REVO   ·   NOZZLE ONLY','A dedicated extended-reach nozzle in 0.4, 0.6 and 0.8 mm. Try it separately from the Revo HF nozzle. Recheck tip Z, cooling aim and sock clearance with the new length.','First clearance experiment','Nozzle'),
('cht','Bondtech','CHT BiMetal RepRap M6','M6   ·   NOZZLE ONLY','A way to increase melt capacity on a compatible V6-style block. Check thread length and seating. The RepRap nozzle alone does not convert a fixed-nozzle Bambu hotend.','First nozzle-only flow experiment','Nozzle')]
def photo(k):return {'revo':'ldo5','cht':'cht2'}.get(k,k)
def src(k):return {'revo':'ldo'}.get(k,k)
def ref(k):return {'revo':('LDO photo','ldo'),'rx':('CAD','custom'),'chube':('Specs','chubemain'),'dhf':('V19 CAD','project'),'goliath':('VzBoT','vz')}.get(k,('DownDraft','guide'))
nav=[('DownDraft mounts','guide'),('Voron builders','forum'),('2026 discussion','recent'),('LDO kits','ldo'),('Flow testing','flow'),('V19 CAD','project')]
tips=[('Which fits first?','I’d model Revo Voron first to keep the low fan. Compare its high-flow nozzle with the separate Belt nozzle for clearance.','For a fair trial, keep the same extruder, filament, nozzle diameter and layer geometry.'),('How much flow?','A 0.45 mm line × 0.20 mm layer × 300 mm/s calls for about 27 mm³/s. At 500 mm/s, that rises to 45 mm³/s.','Manufacturer peaks use different tests. Check sustained flow with your own PETG, ABS or ASA.')]
head=['Familiar Voron choices and low-fan options','Higher flow, custom mounts and nozzles']
sub=['Rapido, Revo and Dragon are recurring community choices. This guide uses build reports and kit support, with no verified market-share ranking.','Rapido X and Goliath are the first high-front candidates to model. The last two options change only the nozzle on a compatible hotend.']
for k,v in [('R','Regular'),('B','Bold'),('M','Medium')]:pm.registerFont(TTFont(k,'/usr/share/fonts/noto/NotoSans-'+v+'.ttf'))
W,H=1360,1010
p=Canvas(str(out/'Voron-hotends.pdf'),pagesize=(W,H));p.setTitle('Voron Trident • Hotends and nonplanar nozzle options');p.setAuthor('Nonplanar')
ink='#112e38';teal='#087969';back='#edf3f2';slate='#39535e';copper='#a64929';white='#ffffff'
def rect(x,y,w,h,col,r=0):
 p.setFillColor(C(col));p.roundRect(x,H-y-h,w,h,r,stroke=0,fill=1)
def text(x,y,s,fs=13,f='R',col=ink,right=False):
 p.setFillColor(C(col));p.setFont(f,fs);(p.drawRightString if right else p.drawString)(x,H-y,s)
def para(x,y,s,w,fs=13,f='R',col=ink,leading=17):
 lines=simpleSplit(s,f,fs,w)
 for j,l in enumerate(lines):text(x,y+j*leading,l,fs,f,col)
 return len(lines)
def link(x,y,s,key,col=teal,sz=12):
 text(x,y,s,sz,'B',col);w=pm.stringWidth(s,'B',sz);p.linkURL(links[key],(x,H-y-4,x+w,H-y+sz),relative=0);return w
def box(i,row,x,y):
 k,m,n,mt,blurb,tag,category=row
 w=311;h=378;rect(x,y,w,h,white,10)
 rect(x+15,y+14,31,22,back,5);text(x+30.5-7,y+29,f'{i+1:02}',12,'B',teal)
 text(x+w-15,y+29,m.upper(),11,'B',slate,True)
 p.drawImage(ImageReader('product_'+photo(k)),x+14,H-y-179,w-28,137,mask='auto',preserveAspectRatio=True)
 p.linkURL(links[src(k)],(x+12,H-y-180,x+w-12,H-y-39),relative=0)
 text(x+16,y+204,n,18 if len(n)<24 else 16.2,'B')
 col=copper if mt.startswith(('CHECK','CUSTOM')) else teal
 text(x+16,y+225,mt,11.6,'B',col)
 l=para(x+16,y+248,blurb,w-32,13.2,'R',slate,17.4)
 if l>6:print('too long',k,l)
 if pm.stringWidth(n,'B',18)>w-32:print('title',k)
 key=ref(k);link(x+16,y+359,'Model files' if k=='dhf' else 'Product page',k)
 link(x+174,y+359,*key)
for pg in range(2):
 rect(0,0,W,H,back);rect(0,0,W,7,teal)
 text(37,38,'NONPLANAR    /    VORON TRIDENT    /    DOWNDRAFT 4010',13,'B',teal)
 text(W-37,38,'13 DEC 2026     •     0%d / 02'%(pg+1),12,'M',slate,True)
 text(36,81,head[pg],32,'B');text(37,111,sub[pg],14.5,'M',slate)
 for j in range(7):
  i=pg*7+j;box(i,entries[i],36+(j%4)*325,133+(j//4)*392)
 x=36+3*325;y=525
 rect(x,y,311,378,ink,10);t=tips[pg];text(x+20,y+41,'TRIDENT    /    DECISION NOTES',12,'B','#76e6cc')
 text(x+20,y+85,t[0],21,'B',white)
 para(x+20,y+121,t[1],267,15.8,'M',white,22)
 para(x+20,y+254,t[2],267,14,'R','#cce2e1',20)
 rect(36,926,W-72,1,'#bfd0cd')
 text(37,951,'LOW / MID / HIGH indicate the heatsink fan position. Check variant-specific parts against the custom cover. Product images are linked to sources and shown at different scales.',12.8,'R',slate)
 x=37
 for title,key in nav:x+=link(x,980,title,key,teal,12.5)+32
 text(W-37,980,'11 hotends    /    1 drive kit    /    2 nozzles',12,'B',slate,True)
 p.showPage()
p.save()
