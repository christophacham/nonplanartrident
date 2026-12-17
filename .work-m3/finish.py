from pathlib import Path
import csv,zipfile,shutil,json
root=Path('../outputs/R2 250');o=root/'M3 audit'
rows=list(csv.reader((o/'M5 register.csv').open()))[1:]
assert sum(r[2]=='T-nut' for r in rows)==80
for d,label in [('hook','39F Fixed stop'),('saddle','42B Braided umbilical'),('housing','20F Shared cable housing')]:
 target=o/label;target.mkdir(exist_ok=True)
 for f in Path(d).iterdir():
  if f.suffix in ['.step','.stl','.3mf'] or d=='hook':shutil.copy2(f,target/f.name)
for i in ['39F Fixed stop','42B Braided umbilical']:
 dest=root/i
 for f in (o/i).iterdir():shutil.copy2(f,dest/f.name)
 if i.startswith('39'):
  old=dest/'Previous M5 - superseded';old.mkdir(exist_ok=True)
  for f in list(dest.glob('39F B*'))+list(dest.glob('*.jpg')):shutil.move(f,old/f.name)
  t=dest/'Read me.md';s=t.read_text()
  s=s.replace('39F B','39F M3').replace('39F%20B','39F%20M3').replace('9.92 g','10.02 g').replace('M5 × 10 button-head screws and two M5 nuts','M3 × 10 socket-head screws and two M3 drop-in T-nuts').replace('for button heads','for socket heads').replace('5.35 mm','5 mm')
  t.write_text('\n'.join(l for l in s.splitlines() if '.jpg' not in l)+'\n')
 else:
  t=dest/'Read me.md';s=t.read_text().replace('M5 × 10 button-head','M3 × 10 socket-head').replace('matching M5','matching M3')
  t.write_text(s)
shutil.copy2(root/'Source/Voron LICENSE',o/'Voron LICENSE')
for f in ('check.log','slice.log'):shutil.copy2(f,o/f)
(o/'Read me.md').write_text("""# Trident R2 250 · M3 accessory update · V47

V46 is the recovery point. Use the M3 files in this folder in place of the old 39F B, V45 saddle and V41 cover mount prints. Do not use the older M5 print projects for these parts.

| Assembly | Reprint | M3 × 10 socket head + M3 drop-in T-nut for 6 mm slot |
|---|---|---:|
| 39F Dual 4010 | Orange fixed stop | 2 |
| 42B Dual 4010 | Rear saddle only | 1 |
| 20F Shared | Upper and lower cover mounts | 4 |

The hook retains its 21.5 mm screw spacing and contact face. Its clearance holes are 3.4 mm and the flat-bottomed pockets are 6.6 mm across before the entrance chamfer. Nominal screw projection is 5 mm. The sleeve guides, tray and lid stay unchanged. Check actual T-nut dimensions, engagement, seating and repeat-load behavior before use. The 39F H2S slice completed with 0 support time and an empty plate warning. Bambu Studio logged an invalid T65535 command in the end sequence. Review the profile and re-slice before printing. No G-code is supplied.

## Audit scope

The register lists named M5 hardware in the working chassis and the moving beds. Filter Type to T-nut. Use Shared plus exactly one bed. The two beds are alternatives. The chassis names and slot-nut quantities were checked against Main. Positions are bounding-box centres from the saved printer geometry and level bed exports, rounded in millimetres. They are for locating components, not hole centres. Index values are local assembly or geometry indices. Older studies and stock reference 90 are separate. Eight suppressed frame T-nuts are excluded. Some lower-frame nuts may be unused. Check mating hardware before ordering.

The 59 shared slot nuts and 9 Hybrid or 12 R2 slot nuts remain M5. Other M5 components include frame screws, heat-set inserts, spacers and lift hardware. Three M5×16 screw references in the CAD snapshot (1911, 2054, 2068) were not independently matched by the live screw-name filter. They remain listed for review. Name filtering cannot identify every generic imported fastener. This is not a verified purchasing BOM.

An M3-only rebuild requires re-engineering the remaining interfaces. In particular, the Hybrid ball, standoff and stud have mating M5 threads. A smaller screw cannot directly engage those threads. The factory joints, idlers and Z supports require mechanical validation before substitution. The original source assemblies remain available.
""")
(o/'M5 locations.html').write_text("""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>Trident R2 · M5 locations</title><style>body{font:15px system-ui;color:#172937;margin:4% auto;width:94%;max-width:1100px}h1{font-size:29px}small{color:#526173}button,select,input{font:inherit;padding:9px;margin:3px;border:1px solid #b6cad1;border-radius:6px;background:white}button.on{background:#075c61;color:white}table{width:100%;border-collapse:collapse;text-align:left}td,th{padding:9px;border-bottom:1px solid #dae3e7;font-variant-numeric:tabular-nums}th{position:sticky;top:0;background:#163844;color:white}td:nth-last-child(-n+3){text-align:right}tr:hover{background:#fff2df}strong{color:#9e420b}section{overflow:auto;max-height:62vh}</style><small>V47 / TRIDENT R2 250</small><h1>Remaining M5 hardware</h1><div id=modes></div><select id=kind><option>T-nut</option><option>All hardware</option><option>Screw</option><option>Insert</option><option>Spacer</option><option>Ball</option><option>Standoff</option></select><input id=find placeholder="Filter by name or group"><p id=summary></p><section><table><thead><tr><th>Ref</th><th>Group</th><th>CAD component</th><th>X</th><th>Y</th><th>Z</th></tr></thead><tbody id=items></tbody></table></section><p>Saved CAD box centres in mm. Front is low Y. Select one bed to include its moving hardware with the shared chassis. Eight suppressed frame nuts excluded. The three revised accessory groups now use M3.</p><small>Reference inventory, not a purchase list. See Read me.md for verification limits.</small><script>const data="""+json.dumps(rows)+""";let mode='Hybrid V2';function show(){let r=data.filter(x=>(mode==='Both designs'||x[0]==='Shared'||x[0]===mode)&&(kind.value==='All hardware'||x[2]===kind.value)&&x.join(' ').toLowerCase().includes(findBox.value.toLowerCase()));summary.innerHTML='<strong>'+r.length+' entries</strong> &nbsp; '+['Shared','Hybrid V2','R2 mounts'].map(k=>k+' '+r.filter(x=>x[0]===k).length).join(' · ');items.replaceChildren();for(let x of r){let tr=items.insertRow();for(let v of [x[5],x[0]+' / '+x[1],x[3],...x.slice(-3).map(y=>Number(y).toFixed(1))])tr.insertCell().textContent=v}for(let b of modes.children)b.className=b.textContent===mode?'on':''}let findBox=document.querySelector('#find');for(let s of ['Hybrid V2','R2 mounts','Both designs']){let b=document.createElement('button');b.textContent=s;b.onclick=()=>{mode=s;show()};modes.append(b)}kind.onchange=findBox.oninput=show;show()</script>""")
p=root/'Read me.md';s=p.read_text()
if '## M3 accessory' not in s:s=s.replace('\n','\n\n## M3 accessory mounts · V47\n\nUse [39F, 42B and 20F M3 replacements](M3%20audit/Read%20me.md). Earlier M5 prints for these mounts are superseded. [Remaining M5 hardware](M3%20audit/M5%20locations.html) · [M3 files and audit](V47%20-%20M3%20mounts%20and%20audit.zip)\n',1);p.write_text(s)
with zipfile.ZipFile(root/'V47 - M3 mounts and audit.zip','w',zipfile.ZIP_DEFLATED)as z:
 for f in sorted(o.rglob('*')):
  if f.is_file():z.write(f,f.relative_to(o))
with zipfile.ZipFile(root/'V47 - M3 mounts and audit.zip')as z:print(z.testzip(),len(z.namelist()))
