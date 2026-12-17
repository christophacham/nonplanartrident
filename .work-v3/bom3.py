import os,json,csv
from pathlib import Path
p=Path(os.environ['OUT'])
u=json.loads(Path('onshape.txt').read_text())
parts=[
('Rod end','1005008450389532','Right Thread / M4 • male SA4T/K',1,3,1,3,9.26,'22.10 shown for one','Measure before committing. Ø4 bore, 7 mm inner ring, Ø14 head, 30 mm centre to tip. Do not substitute SI4.'),
('Shielded bearing','32822391054','694ZZ • 4×11×4 mm',2,6,10,1,37.15,'Choice','Check shield recess and inner shoulder before accepting shims.'),
('Side pivots','1005004146573675','d4-M3 / 4mm (10pcs)',2,6,10,1,30.17,'Free shown','Choose the shoulder length, not the total length. M3×0.5 end.'),
('Cross pin','1005004146573675','d4-M3 / 12mm (10pcs)',1,3,10,1,37.61,'Check combined','Clamp the inner ball faces. Inspect runout and axial grip.'),
('Bearing shims','1005010759625221','M4x6 kit • 10 each of five sizes','4 × 0.5 + 2 × 0.2','10 × 0.5 + 8 × 0.2 + 2 × 0.3',50,1,28.25,'Choice','Use 0.2 + 0.3 under two heads for nominal 0.5. Sort and measure before assembly.'),
('Jam nut','4000224495098','M4 25pcs • DIN 6923 flange',1,3,25,1,25.57,'Choice','Flange toward the 2020 face. Verify under-flange height and slot engagement.'),
('Lower-slot nut','1005005553086770','20-M4 20pcs • EU 2020',1,3,20,1,13.79,'14.65 shown','Hammer-head nut. Check orientation and that 5 mm projection cannot bottom. Use the actual extrusion section.'),
('Saddle screws','32810872544','12.9 Class steel / M3 50pcs / 6mm',4,12,50,1,19.29,'Choice','3.2 mm grip, 2.8 mm nominal engagement. Measure the actual blind threads.'),
('Radial guide','1005008502351275?12000045451472260','MGN12C / 100mm',1,3,1,3,87.80,'Prior V2 cart','Reuse complete short block and matched guide. Four holes at 25 pitch and 12.5 mm ends.'),
('Rail screws','32810872544?12000037536050577','12.9 Class steel / M3 50pcs / 8mm',4,12,50,1,19.39,'Prior V2 cart','Rail into tapped arm, four per station.')]
def url(uid):
 num,_,sku=uid.partition('?')
 return 'https://www.aliexpress.com/item/'+num+'.html'+('?sku_id='+sku if sku else '')
cost=[round(price*qty,2) for _,_,_,_,_,_,qty,price,_,_ in parts]
with (p/'V3 AliExpress BOM.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f)
 w.writerow(['Part','Variant to select','One module','Full lift','Units per pack','Packs if needed','NOK per pack','NOK line','Scope','Delivery note','Product','Fit check'])
 for j,(name,uid,opt,trial,total,each,qty,price,ship,note) in enumerate(parts):
  w.writerow([name,opt,trial,total,each,qty,price,cost[j],'V3 specific' if j<8 else 'Reuse if available',ship,url(uid),note])
 for i,name,num in [(1,'Aluminium FL arm',1),(2,'Aluminium FR arm',1),(3,'Aluminium rear arm',1),(4,'Bearing saddle',3),(5,'Swing bracket',3)]:
  w.writerow([name,'Custom CNC',int(i in (1,4,5)),num,'','','','','Quote separately','',str(next((p/'Parts').glob(f'{i:02d}*.step')).relative_to(p)),'Nominal STEP. Review fits, tool radii and threads before manufacture.'])
s=['# Trident R2 250 · Hybrid V3','',
'15 December 2026 · Engineering prototype · Prices in NOK for Norway','',
' · '.join(f'[{name}]({u[k]})' for name,k in [('Compare joints','S'),('Compare arms','T'),('Pose the lift','W'),('Exploded view','X'),('Source modules','U'),('Motion feature','V')]),'',
'![Onshape. V2 at left and V3 at right](Views/V2%20and%20V3.jpg)','',
'**Start with one front-left joint.** The SA4T/K rod end replaces the V2 ball and printed socket. Two 694ZZ bearings carry a second rotation on the orange bracket. This allows large bed tilts with a small angular demand across the eye. The rod end and two bearings are purchased as complete units. The mounting parts are custom. V3 does not have the zero-clearance specification of a preloaded industrial spherical rolling joint.','',
'## AliExpress order guide','',
'Each link opens the product page. Match the variant column because AliExpress can reset the selection. Prices are observed listing values before shipping, tax and basket adjustments. No parts were ordered. [Order list with fit notes](V3%20AliExpress%20BOM.csv)','',
'| Part | Variant | Used for three | Order | NOK |','|---|---|---:|---:|---:|']
for j,(name,uid,opt,trial,total,each,qty,price,ship,note) in enumerate(parts):
 s.append(f'| [{name}]({url(uid)}) | {opt} | {total} | {qty} × {each} | {cost[j]:.2f} |')
s.extend(['',f'**New parts for V3 cost about {sum(cost[:8]):.2f} kr** if the matched guides and M3×8 rail screws are on hand. Including the last two rows at their V2 prices gives **{sum(cost):.2f} kr**. The SA4 listing showed 22.10 kr delivery for one, the hammer nuts 14.65 kr. Several Choice listings showed free shipping over 104.77 kr. Combined freight and the nine custom pieces are unpriced. Machining could dominate the total.','',
'One shim kit works at nominal dimensions. Use 0.5 + 0.2 mm inside each bearing. Use 0.5 mm under four pivot heads and 0.3 + 0.2 mm under the other two. CAD uses a single nominal 0.5 mm body for each outer pack. Match actual widths before assembly. A second kit only makes sense for extra selective fitting.','',
'Reuse the original Z hardware, T8 nuts, vertical blocks, frame and wiring. The V2 ball, stud, sleeve, coupling, M5 slot nuts, M3×20 cap screws and heat inserts are outside this V3 build. The machined arm has tapped holes. Keep the V2 parts if comparing physically.','',
'[SA4 selection](Views/SA4%20selection.jpg) · [Seller dimensions](Views/SA4%20dimensions.jpg) · [694ZZ selection](Views/694%20selection.jpg) · [Shoulder screw drawing](Views/Pin%20dimensions.jpg)','',
'![Both arms at the same bed pose](Views/Complete%20arms.jpg)',''])
(p/'Read me.md').write_text('\n'.join(s))
print(sum(cost),sum(cost[:8]))
