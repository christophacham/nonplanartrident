import json
from pathlib import Path
source=Path('../.working-native')
p=json.load(open('last.json'))
# Locations of the service side of each representative interface in the installed frame.
items={};ports={}
def mod(k,label,x0,x1,y0,y1,hi,lo):
 items[k]=[label,[x0,y0,lo],[x1,y1,hi]]
mod('J1','24 V distribution',-203,-180,280,299,-530,-542)
mod('J2','Blower driver interface',-204,-186,244,273,-530,-543)
mod('J3','Servo interface',-203,-189,213,236,-529,-541)
# Service side of manual fan speed board on the original seats
mod('J4','Manual fan control PCB',-60.8,-11.7,72.3,115,-536.9,-538.5)
mod('J4a','Front fan output',-51,-36,71,78,-538.5,-545.8)
mod('J4b','Rear fan output',-51,-36,109,116,-538.5,-545.8)
mod('J4c','Manual control input',-62,-55,85,96,-538.5,-546)
mod('J5L','Switched line distribution',-254,-244.8,335,349,-528,-541)
mod('J5N','Neutral distribution',-264.5,-255,335,349,-528,-541)
mod('J5P','Protective earth distribution',-276.5,-265.5,335,351,-528,-541)
def pad(k,a,code,x,y,s=None):
 q=p[k];z=items[code][2][-1];end=[x,y,z]
 ports[k,a]=[code,end]
 if s is None:s=[x,y,z+8]
 if a:q[-1:]=[s,end]
 else:q[:1]=[end,s]
for i,k in enumerate(['D10','D11','D12']):pad(k,1,'J1',-200+i*5.5,295)
for i,k in enumerate(['E00','E01']):pad(k,0,'J1',-198+i*5,283)
for i,k in enumerate(['V01','V02']):pad(k,0,'J1',-188+5*i,283)
for i,k in enumerate(['K04','K05']):pad(k,1,'J1',-183,290+5*i)
for i,k in enumerate(['F00','F01','F02']):pad(k,1,'J2',-200+i*5,257)
for i,k in enumerate(['E00','E01']):pad(k,1,'J2',-198+i*6,269)
for i,k in enumerate(['F10','F11','F12']):
 x=-189-5*i;y=247
 p[k][0:2]=[[x,y,-530],[x,y,-525],[-179-3*i,243,-525]]
 ports[k,0]=['J2',[x,y,-530]]
for k,side,x,y in [('S01',1,-200,216),('S10',0,-197,233),('S11',0,-192,233),('S12',0,-192,222)]:
 pad(k,side,'J3',x,y)
# distinct stand-ins at the planned power branches
for k,i,x,y in [('A02',1,-252,346),('A10',0,-248,338),('A20',0,-252,338),('A31',0,-248,346),('A03',1,-262,346),('A11',0,-258,338),('A21',0,-262,338),('A33',1,-258,346),('A04',1,-269,344),('A12',0,-269,338),('A22',0,-274,338),('A34',1,-269,349),('A35',0,-274,349),('A36',0,-274,344)]:
 pad(k,i,'J5L' if x>-255 else 'J5N' if x>-265 else 'J5P',x,y)
# give the existing bed tails clearance around the edge of the block
p['A33'][4:5]=[[-236,353,-524],[-252,355,-522]]
p['A34'][3:5]=[[-236,368,-528],[-257,357,-521]]
# Supply pair tees to modeled terminal positions
p['S10'][-1:]=[[-217,49.55,-543],[-225.2,49.55,-541],[-225.2,49.55,-538.3]]
p['S11'][-1:]=[[-218.8,57.55,-547],[-225.2,57.55,-544],[-225.2,57.55,-538.3]]
p['D12'][:1]=[[-229,57.55,-538.3],[-229,57.55,-553],[-214,57.55,-548]]
# move signal from space beside header to plug center
p['S12'][-2][1]=p['S12'][-1][1]=238.71
# small purple markers for unresolved mechanical bond interfaces 
# A35, A36 are placeholders for the bond, not a claim of an installed lug
mod('J6','Frame bond point',-263,-255,377,380,-524,-532)
mod('J7','SSR backplate bond',-106,-100,342,344,-519,-524)
source.joinpath('mock.json').write_text(json.dumps(items))
source.joinpath('port.json').write_text(json.dumps({k+'-'+str(a):v for (k,a),v in ports.items()}))
Path('newseed.json').write_text(json.dumps(p))
