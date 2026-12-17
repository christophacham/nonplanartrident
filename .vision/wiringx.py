from pathlib import Path
import html
out=Path('../outputs/R2 250/70 Rear C - Radxa')
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1540" height="980" viewBox="0 0 1540 980"><rect width="1540" height="980" fill="#f4f7fa"/>']
ink='#122d42';blue='#12659a';green='#087763';amber='#ac5313';mid='#456172';white='#ffffff';rule='#c6d3df'
def rect(x,y,w,h,c=white,r=9,st='none'):
 s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{st}" stroke-width="2"/>')
def t(x,y,a,n=23,c=ink,w=500,an='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="Open Sans,sans-serif" font-weight="{w}" font-size="{n}" text-anchor="{an}" fill="{c}">{html.escape(a)}</text>')
def l(path,c=blue,n=4):
 s.append(f'<path d="{path}" fill="none" stroke="{c}" stroke-width="{n}" stroke-linejoin="round" stroke-linecap="round"/>')
def circ(x,y,r,c):
 s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
t(47,62,'Trident R2 250   /   Six-camera wiring',42,ink,700)
t(48,102,'Fixed 3DO enclosure sensors     •     Radxa X4 bench layout     •     One DSP board per camera',24,mid)
rect(42,133,1456,154,white,12,rule)
t(68,169,'REPEAT FOR EACH STATION',17,mid,700)
rect(74,190,62,62,ink);circ(105,221,23,'#405d70');circ(105,221,15,'#39c0c3')
t(164,212,'IMX258',22,ink,700);t(164,241,'Adjustable lens',19,mid)
l('M 327 220 H 518',amber,9)
t(421,200,'100 mm flex',19,amber,700,'middle')
rect(520,189,148,65,green);rect(525,202,12,39,white,2);rect(555,201,37,39,ink,3);rect(632,203,34,34,white,3);t(592,275,'V2.5 DSP',18,ink,700,'middle')
l('M 669 220 H 929',blue,5);t(803,201,'1.5 m USB lead',19,blue,700,'middle')
rect(926,207,53,26,ink,3);rect(979,210,27,20,mid,2)
t(1032,212,'USB-A',21,ink,700);t(1032,241,'Host or powered hub',18,mid)
t(1288,207,'5 V from USB',20,green,700);t(1288,241,'No 24 V feed',19,amber,700)
t(48,348,'STATION',18,mid,700);t(510,348,'EXTERNAL HUB',18,mid,700);t(959,348,'LINUX HOST',18,mid,700);t(1300,348,'NETWORK',18,mid,700)
rect(944,370,282,423,ink,18)
rect(492,579,273,214,'#ddecf4',12,'#99bcd0')
t(629,612,'ORICO 7 Port EU',22,blue,700,'middle')
for j,(id,n) in enumerate([('C','Rear crossrail'),('E','Left upright'),('F','Right upright'),('A','Left upper rail'),('B','Right upper rail'),('D','Front upper rail')]):
 y=403+61*j+(58 if j>=3 else 0)
 rect(46,y-23,307,48,white,8,rule);rect(46,y-23,50,48,green if j<3 else blue,7)
 t(71,y+9,id,23,white,700,'middle');t(111,y+8,n,20,ink,600)
 l('M 354 %d H %d'%(y,944 if j<3 else 492),green if j<3 else blue,4)
 if j>=3:
  rect(492,y-9,20,18,blue,2);t(530,y+7,'Data '+str(j-2),18,ink,600)
 else:
  rect(944,y-12,30,24,'#7ce7d2',3);t(992,y+6,'Direct USB '+str(j+1),18,white,600)
l('M 765 700 H 944');t(855,685,'Uplink',18,blue,700,'middle')
rect(944,688,30,24,'#88caef',3);t(992,706,'USB 3 port',19,white,600)
t(1085,598,'Radxa X4',31,white,700,'middle');t(1085,633,'8 GB / 64 GB eMMC',19,'#c3dde9',500,'middle')
l('M 1226 586 H 1312',mid,4);rect(1312,528,184,111,white,9,rule)
t(1404,575,'Wired LAN',22,ink,700,'middle');t(1404,608,'Cat 5e or 6',19,mid,500,'middle')
for x,a in [(629,'Hub supply · 12 V'),(1085,'PD 30W · USB-C')]:
 l(f'M {x} 793 v 32',amber)
 rect(x-145,825,290,52,'#ffead6');t(x,858,a,21,amber,700,'middle')
t(49,922,'Start with C and E directly connected. Add each feed separately and monitor all active channels together.',22,ink,600)
t(49,956,'If USB capture drops frames, split the six cameras across two hosts. The hub shares one upstream link.',20,mid)
s.append('</svg>');(out/'Wiring.svg').write_text(''.join(s))
