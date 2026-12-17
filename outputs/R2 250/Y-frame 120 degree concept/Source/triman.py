import csv,math,os
from pathlib import Path
out=Path(os.environ['TR']);old=Path(os.environ['HC'])
a=list(csv.reader((old/'Frame and lift BOM.csv').open(encoding='utf-8-sig')))
b=[a[0],['Frame','All three arms','HFS5-compatible 2020 slot 6, L150 square ends',3,'Cut 3 from one new 500 mm length, or shorten the front 155 mm pair at their inner ends and replace the 125 mm rear.'],
['Joint','120 degree aluminium bracket','2020 - 120 (2pcs)',3,'Two packs supply four. Confirm 60 mm per leg, side hole centres and 15 mm wide face. https://www.aliexpress.com/item/1005013573516714.html'],
['Joint','Button screw','M5 × 12',6,'Two per bracket. Confirm projection through the actual bracket and washer.'],
['Joint','Washer','5.3 ID × 10 OD × 1',6,'One under each side screw.']]
for r in a[6:]:
 if r[1]=='T-slot nut' and 'M5' in r[2]:r[3:]=['10','6 joint + 2 cable stay + 2 rear accessory bar.']
 if r[1]=='Printed forks':r[4]='Use both new 120 front forks. Keep the compact-stay rear fork.'
 if r[1]=='T-slot nut' and 'M3' in r[2]:r[4]='12 rail + 3 bed + 6 stops. See assembly notes for orientation.'
 b.append(r)
with (out/'Frame and lift BOM.csv').open('w',encoding='utf-8-sig') as f:csv.writer(f).writerows(b)
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 420 297"><rect width="420" height="297" fill="white"/><g font-family="Noto Sans,sans-serif" fill="#19364a" font-size="3.6"><text x="12" y="13" font-weight="bold" font-size="6.4">Y120   /   Assembly template</text><text x="12" y="21">Top view   •   A3 landscape   •   Print at 100%</text><text x="12" y="30">Verify 100 mm between the ticks.</text><path d="M12 37h100M12 34v6M112 34v6" stroke="#173448" stroke-width=".35"/><text x="12" y="52">Three 150 mm square-cut arms</text><text x="12" y="59">The black outlines locate the profiles.</text><text x="12" y="66" fill="#09756a">Teal targets mark the bed screws.</text><text x="12" y="73" fill="#ae5212">Orange marks the side screw axes.</text><text x="307" y="14" font-weight="bold" font-size="5">Bed hole check</text><text x="307" y="23">Front spacing   240 mm</text><text x="307" y="30">Rear to front line   205 mm</text><text x="307" y="37">All three junction angles   120°</text><text x="307" y="47">Junction lies 15.72 mm forward</text><text x="307" y="54">of the original bed centre.</text><text x="210" y="12" text-anchor="middle" font-weight="bold">REAR</text><g transform="translate(210,173)">']
for a in (210,330,90):
 start=5.717967697 if a==90 else 11.509652907
 d=135.717967697 if a==90 else 240/(3**.5)
 svg.append(f'<g transform="rotate({-a})"><rect x="{start}" y="-10" width="150" height="20" fill="#f5f8f9" stroke="#163245" stroke-width=".32"/><path d="M0 0H170" stroke="#647d8d" stroke-width=".15" stroke-dasharray="4 1"/><path d="M53.7735 -14v28" stroke="#c1651d" stroke-width=".3" stroke-dasharray="2 1"/><g transform="translate({d} 0)" fill="none" stroke="#09756a" stroke-width=".31"><circle r="5"/><circle r="1.7"/><path d="M-7 0H7M0 -7V7"/></g></g>')
svg.append('<circle r="1.1" fill="#173448"/><text y="112" text-anchor="middle" font-weight="bold">FRONT</text></g></g></svg>')
(out/'A3 Y120 template.svg').write_text(''.join(svg))
