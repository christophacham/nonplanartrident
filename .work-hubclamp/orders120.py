from pathlib import Path
import csv,os,html
from decimal import Decimal
dest=Path(os.environ['TR'])
rows=[]
def line(item,option,needed,packs,price,id,note):
 rows.append((section,item,option,needed,packs,Decimal(str(price)),Decimal(str(price))*packs,'https://www.aliexpress.com/item/'+str(id)+'.html',note))
section='Missing'
line('Frame stock','2020 T Black · 500mm','3 × 150 mm',1,'133.00',1005008479766199,'Four open slots. Saw and square all three ends to length. Alternatively order three 150 mm pieces at 88.33 kr each. Check the slot section against your nuts.')
line('120° side brackets','2020 - 120 (2pcs)','3',2,'41.96',1005013573516714,'Four supplied. Confirm 60 mm per leg, 15 mm width, 5.8 mm wall and Ø5.5 holes at 12 mm from ends. No 135° brackets or pivot hinges.')
line('Female rod ends','PHS6 · Right Thread · M6 × 1','3',3,'30.74',1005008721384963,'The listing defaults to Left Thread. Check Ø6 bore, 9 mm ball width, 30 mm centre to face, usable thread depth and swivel.')
line('Fork cross pins','d6-M5 · 25mm (10pcs)','3',1,'81.41',1005004146573675,'Ø6 smooth shoulder. Check the threaded end fully engages the locking nut.')
line('Roll shafts','d8-M6 · 25mm (10pcs)','3',1,'116.52',1005004146573675,'Second size from the same listing. Check shoulder fit, finish and M6 engagement in the eye.')
line('Roll bushings','SF-1 · 8 × 10 × 10 mm · 10 pcs','6',1,'29.10',32551479970,'Two per carrier. Candidate replacement for the modelled bronze sleeve. Measure before machining carrier bores.')
line('Roll thrust shims','50pcs M8x14 · 0.5mm thick','6',1,'32.47',1005010403430995,'Two per carrier. Verify clearance over the shaft and set thickness to the measured stack.')
line('Rod-end side spacers','50pcs M6x9 · 1mm thick','12 shims',1,'39.71',1005010403430995,'Trial substitute for six 6 × 9 × 2 mm rings. Stack two 1 mm shims on each side of each ball. Check clearance and free articulation.')
line('Cross-pin locknuts','M5 50pcs · DIN 985','3',1,'29.16',1005011962567027,'M5 × 0.8, 8 mm across flats. Check thread protrusion and temperature rating before use.')
line('Joint and stay buttons','M5 (10pcs) · 12mm · ISO 7380','8',1,'17.66',32969042589,'Six for brackets and two for the compact cable stay.')
line('Bracket washers','50pcs M5x10 · 1mm thick','6',1,'40.63',1005010403430995,'Target Ø5.3 clearance × Ø10 × 1 mm. Verify actual ID.')
line('Rear bar buttons','M5 (10pcs) · 18mm · ISO 7380','2',1,'18.60',32969042589,'Reuse if already fitted to rear accessory bar.')
line('Rear guide buttons','M3 (50pcs) · 10mm · ISO 7380','4',1,'22.58',32969042589,'Reuse two original ones if available. Four total on the rear MGN9H block.')
line('Bed screws','20pcs M3x32 Full · DIN 912','3',1,'47.56',1005004912374427,'Full thread. Verify recess and engagement with each slot nut.')
line('Bed spacer stock','OD 10 x ID 4mm · 300mm','3 × 24 mm',1,'55.38',1005006999882454,'Raw aluminium tube. Finish three equal, square 24 mm standoffs and open each bore to Ø4.2 mm per CAD. Skip if machining from other stock.')
line('Cable ties','2.5x100mm · 100 pcs','1 + 2 existing',1,'28.23',1005008233737846,'One at the fork. Reuse or replace the two boot ties. Skip if already stocked.')
section='In cart'
line('Linear guide kits','MGN12C · 100mm','3 kits',3,'91.53',1005008502351275,'One short carriage per rail. Verify four holes on 25 mm pitch and 12.5 mm end distances.')
line('Rail and block screws','12.9 Class steel · M3 50pcs · 8mm','24',1,'19.51',32810872544,'DIN 912 socket heads. Four per rail plus four per carriage.')
line('Stop screws','M3 (50pcs) · 8mm · ISO 7380','6',1,'20.59',32969042589,'Low button heads. Confirm Ø5.7 × 1.65 mm maximum.')
line('M5 slot nuts','50pcs · 2020 - M5','10',1,'66.92',1005003678960619,'Six for the brackets, two for the stay, two for the rear bar. Verify the slot fit.')
line('M3 slot nuts','100pcs · 2020 - M3','21',1,'150.79',1005003678960619,'12 rail, 6 stop and 3 bed. Check the offset roll-in shape at the inner stops. The additional hammer nuts are not counted.')
line('Heat-set inserts','30pcs · M3 × 5 OD × 4 mm','12',1,'31.71',1005007197864691,'Four per printed fork. Confirm dimensions and test on a printed sample.')
tot=[sum(x[6] for x in rows if x[0]==s) for s in ('Missing','In cart')]
print(tot,sum(tot))
with (dest/'Y120 AliExpress.csv').open('w',encoding='utf-8-sig',newline='')as f:
 w=csv.writer(f);w.writerow(['Cart on 17 Dec 2026','Component','Select this option','Installed or required','Packs total','NOK per pack excl VAT & freight','Goods NOK','AliExpress','Fit and reuse notes']);w.writerows(rows)
doc='''<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Y120 • AliExpress order checklist</title>
<style>body{font:15px/1.45 system-ui;color:#152f40;background:#f5f8f9;margin:0}main{margin:auto;max-width:1100px;padding:24px}h1{letter-spacing:-1px;margin:10px 0}p{max-width:88ch}a{color:#006961;font-weight:650}small{color:#476373;font-size:13px}h2{font-size:19px;margin-top:32px}header{color:#007568;font-weight:700;font-size:13px;letter-spacing:1px}table{border-collapse:collapse;width:100%;font-size:14px;background:white}th{background:#17384b;color:white;text-align:left}td,th{padding:10px 9px;vertical-align:top;border-bottom:1px solid #d4e2e5}td:nth-child(3){width:21%}td:last-child{width:31%}input{accent-color:#08796a;width:17px;height:17px}tr:has(input:not(:checked)){background:#e9eff2;color:#506674}aside{padding:13px;background:#e2f4ed;color:#105248;position:sticky;top:0;font-size:16px;font-weight:600}.wide{overflow:auto}button{float:right;cursor:pointer}section{background:#fff1da;padding:1px 16px;margin-top:22px}@media print{aside{position:static}main{padding:0}button{display:none}td,th{padding:5px;font-size:10px}tr{break-inside:avoid}.wide{overflow:visible}}</style>
<main><header>TRIDENT R2 250 &nbsp; / &nbsp; Y120 &nbsp; / &nbsp; 17 DEC 2026</header><h1>Bed conversion shopping list</h1>
<p>For one <a href="https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/60626f0037dd2e28a6c607a7">5M Y120 bed</a> using an existing Trident R2 250. Each link opens a listing. Match the option exactly, since AliExpress may select another size. Prices are in NOK before freight, tax and checkout discounts.</p>
<aside><button onclick="location.reload()">Reset</button>Selected goods &nbsp; <output id=amt></output></aside><p>Tick or clear packs to estimate your cost. The starting selection covers missing items only. These controls are local and leave your cart unchanged.</p>'''
for s,t in zip(('Missing','In cart'),tot):
 doc+=f'<h2>{s} · {t:.2f} kr</h2><div class=wide><table><thead><tr><th>Use</th><th>AliExpress listing</th><th>Option</th><th>Need</th><th>Packs</th><th>Line, kr</th><th>Before ordering</th></tr></thead><tbody>'
 for a,name,opt,n,q,pr,c,url,note in rows:
    if a!=s:continue
    doc+=f'<tr><td><input type=checkbox aria-label="{name}" value="{c}" {"checked" if s=="Missing" else ""}></td><td><a target=_blank rel=noopener href="{url}">{name}</a></td><td>{opt}</td><td>{n}</td><td>{q} × {pr:.2f}</td><td>{c:.2f}</td><td><small>{note}</small></td></tr>'
 doc+='</tbody></table></div>'
doc+='''<section><p><b>Skip for Y120</b> · The old Ø16 M5 balls, 5 × 7 × 8 sleeves, M5 × 30 studs, M5 coupling nuts and M3 × 20 clamp screws belong to the previous joint. Leave them out of this bed order.</p></section>
<h2>Separate from AliExpress</h2><p>Machine three roll carriers and one upper accessory bar. Print the two Y120 front forks, one rear fork, six rail stops and one compact cable stay. Reuse the plate, heater, magnet, spring sheet, wiring, probe, vertical rails, MGN9H blocks, Z drives and T8 flanges with existing fasteners.</p>
<p>Prototype fit check: measure one bracket, rod end and bush before committing to the machined parts. Confirm free movement, fastener engagement and no slip before loading the bed.</p>
<script>const sum=()=>document.querySelector('output').textContent=[...document.querySelectorAll('input:checked')].reduce((a,b)=>a+Number(b.value),0).toFixed(2)+' kr';document.onchange=sum;sum()</script></main></html>'''.replace('Prototype fit check: measure','For the prototype, measure')
(dest/'Y120 AliExpress.html').write_text(doc)
