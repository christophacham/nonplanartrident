import json
from pathlib import Path
base=Path('../.working-native')
p=json.load(open('n1.json'));b=json.load(open(base/'mock.json'));ports=json.load(open(base/'port.json'))
# reserve compact standalone 5V distribution adapter above PSU output
b['J8']=['5 V fan-out adapter',[-234.9,46.3,-542.0],[-223,61,-536.7004]]
for k,x,y,first in [('P01',-230.4,49.55,True),('P02',-230.4,57.55,True),('D12',-233.3,57.55,True),('P03',-227.4,49.55,False),('P04',-227.4,57.55,False),('S10',-224.65,49.55,False),('S11',-224.65,57.55,False)]:
 dst=[x,y,-542.]
 ports[k+'-'+str(int(not first))]=['J8',dst]
 if first:
  p[k][:2]=[dst,[x,y,-550 if k=='P02' else -547 if k=='P01' else -555]]
 else:
  p[k][-2:]=[[x,y,-547.5],dst];p[k][-3][2]=-548
b['J5L'][1][0]=-253.9;b['J5L'][1][1]=336.5
p['F01'][-3:]=[[-147,282,-520],[-175,250,-516],[-195,257,-520],[-195,257,-530]]
p['F02'][-2:]=[[-171,254,-514],[-190,257,-520],[-190,257,-530]]
# clear the case below the manual control and its terminal apron
p['Z4'][2]=[-31,62,-543];p['Z4'][3]=[-32,84,-521]
for i in range(4):
 for t,bn in [('FL','J4a'),('FR','J4b')]:
  k=t+str(i+1);ports[k+'-1']=[bn,p[k][-1]]
  x,y,z=p[k][-1]
  p[k][-2:]=[[x,y+(-7 if t=='FL' else 7),z],p[k][-1]]
for k in ('V01','V02'):ports[k+'-1']=['J4c',p[k][-1]]
for k in ['A35','A36']:ports[k+'-1']=['J6' if k=='A35' else 'J7',p[k][-1]]
json.dump(b,open(base/'mock.json','w'));json.dump(ports,open(base/'port.json','w'));json.dump(p,open('nseed2.json','w'))
s=Path('adjustNative.py').read_text().replace(' if k.startswith((\'FL\',\'FR\')):m*=0.',""" if k in ['P01','P02']:m[1:3]=1.
 if k in ['P03','P04']:m[-4:-1]=1.
 if k.startswith(('FL','FR')):m[-4:-2]=1.
 if k=='Z4':m[1:4]=1.
 """).replace('m[:-3]=0.','m[:-4]=0.').replace("range(36)","range(27)")
Path('native2.py').write_text(s)
