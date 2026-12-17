import csv,os
from pathlib import Path
p=Path(os.environ['XOUT'])
f=p/'Frame and lift BOM.csv'
old=list(csv.reader((Path(os.environ['FF'])/f.name).open(encoding='utf-8-sig')))
new=[]
for g,n,s,q,x in old:
 if g=='Rear' and n=='Round spacer':continue
 if g=='Rear' and s=='M5 × 20':s='M5 × 12';x='Direct fit into two slot nuts, no spacers. 27.5 mm pitch.'
 if n=='Loom stay':
  n='Compact cable stay';s='44.5 mm overall along the rail';x='Use Compact stay.stl. Reuse the two tie positions at the sleeve boot.'
  new.extend([['Rear','Cable tie','2.5 mm wide, thin nylon, select to fit sleeve',1,'Through rear fork. No separate saddle or metal sleeves.'],['Rear','Rear guide screws','M3 × 10 button head',4,'All four on the rear vertical slider. Reuse two and replace the former two M3 × 25 screws. Verify actual block engagement.']])
 if n=='Printed forks':x='Print the revised Rear fork.stl here. Front pair remains as in the tapered fork set.'
 new.append([g,n,s,q,x])
with f.open('w',encoding='utf-8-sig',newline='') as f1:csv.writer(f1).writerows(new)
s=Path('../.work-flowfork/guide.py').read_text().replace("os.environ['FF']","os.environ['XOUT']").replace('TAPERED FORKS','COMPACT STAY').replace("views/'Under the bed.png'","views/'Bed.png'").replace('Use two M5 × 20 screws with 9 mm spacers at 52 and 99 mm on the rear left for the cable stay. Check the nut sits fully in the slot. Reroute the probe lead.','Fit the short stay directly to the left slot with two M5 × 12 buttons at 23.8 and 51.3 mm from the rear end. Omit the two spacers. See page 4.')
s=s[:s.index('header(4,')]+"""header(4,'CABLE ROUTING','One short stay and a single tie','The bed-side print holds the sleeve exit. At the bend, a 2.5 mm tie runs through the rear fork. The original moving saddle, its two spacers and both long guide screws are removed.')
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
"""+s[s.index('# Full-scale templates.'):]
s=s.replace('See page 4 for the new forks.','See page 4 for the stay and fork tie.')
Path('guide.py').write_text(s)
