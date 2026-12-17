from sheet import *
from html import escape
old=json.load(open('../.working-loom/kit/Source/Inspection paths.json'))
scale=2.85
def x(y):return 102+scale*(y+26)
def yy(z):return scale*(-z-508)
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1380" height="900" viewBox="0 0 1380 900"><style>text{font-family:Arial,sans-serif;fill:#142B3B} .lab{font-size:15px;font-weight:700;letter-spacing:1.7px} .note{font-size:17px;fill:#495f6c}</style><rect width="1380" height="900" fill="#f3f6f8"/>']
def txt(x,y,t,css='note',attr=''):s.append(f'<text x="{x:.1f}" y="{y:.1f}" class="{css}" {attr}>{escape(t)}</text>')
txt(58,45,'TRIDENT R2 250    /    RIGHT SIDE    /    50B ELECTRONICS DECK','lab')
txt(58,96,'Fixed wiring under the deck','','font-size="38" font-weight="bold"')
txt(1317,91,'Front at left    ·    Rear at right','note','text-anchor="end"')
for before,data,y in [(True,old,222),(False,rows,570)]:
 s.append(f'<rect x="49" y="{y-99}" width="1282" height="332" rx="15" fill="white"/>')
 txt(78,y-61,'60   /   Previous routing' if before else '61   /   Deck routing','','font-size="22" font-weight="bold"')
 txt(1300,y-61,('39.5' if before else '5.4')+' mm median jacket gap','note','text-anchor="end"')
 s.append(f'<rect x="{x(10)}" y="{y-22.8}" width="{scale*370}" height="22.8" fill="#3e4d59"/>')
 txt(x(10)+10,y-6,'50B     ·     Z −508 mm','','font-size="14" font-weight="bold" style="fill:white"')
 for depth in (0,20,40,60):
  t=y+depth*scale
  txt(140,t+6,f'{depth} mm','note','text-anchor="end"')
  s.append(f'<path d="M160 {t}H1280" stroke="#bbc9d1" stroke-dasharray="4 6" fill="none"/>')
 s.append(f'<clipPath id="clip{y}"><rect x="157" y="{y-19}" width="1124" height="240"/></clipPath><g clip-path="url(#clip{y})">')
 for r in data:
  k=r['id']
  if k not in wires or k.startswith(('H','M')) or k=='P05':continue
  c=r['color'];p=np.array(r['points'])
  pts=' '.join('%.2f,%.2f'%(x(Y),y+yy(z))for X,Y,z in p)
  s.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="{r["diameter"]*scale:.1f}" stroke-linecap="round" stroke-linejoin="round" opacity=".93"/>')
 if not before:
  for k in T:
   if not k.startswith(('HX','TD','TLF')):continue
   p=np.array(allrows[k]['points']);pts=' '.join('%.2f,%.2f'%(x(Y),y+yy(z))for X,Y,z in p)
   s.append(f'<polyline points="{pts}" fill="none" stroke="#149880" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>')
 s.append('</g>')
txt(61,844,'Green marks deck ties. The Pi USB lead at the front and the connector tails still reach below the main runs.')
txt(61,871,'Gap is measured from the jacket to the flat deck plane. The comparison excludes moving loops, display ribbon and upper routes.')
s.append('</svg>')
(base/'Side comparison.svg').write_text(''.join(s))
