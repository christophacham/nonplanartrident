import json
from pathlib import Path
base=Path('../.working-native')
p=json.load(open('n2.json'));b=json.load(open(base/'mock.json'));ports=json.load(open(base/'port.json'))
b['J8'][1][0]=-233.8;b['J5L'][1][0]=-252.;b['J5L'][1][2]=-539.2
for k,i,x in [('D12',0,-232.55),('P02',0,-229.95),('P04',1,-227.32),('A02',1,-250.25),('A20',0,-250.25),('A10',0,-246.5),('A31',0,-246.5)]:
 p[k][-i][0]=x;ports[k+'-'+str(i)][1][0]=x
 if k[0]=='A':p[k][-2 if i else 1][0]=x
# Move cable jackets into the header and socket mouth where plugs are drawn
# Short plug envelopes bridge from metalwork to cable end
for k in ['A01','A02','A03','A04']:
 p[k][0][1]=333.254 if k in ('A01','A03')else 361.50 if k=='A02' else 335.946
p['A01'][-1][1]=361.5
for k in ['FL1','FL2','FL3','FL4']:p[k][0][0]=-360
for k in ['FR1','FR2','FR3','FR4']:p[k][0][0]=-31.001
for k in ['A10','A11','A12']:p[k][-1][1]=309
for k in ['D01','D02','D03','D04','D10','D11']:p[k][0][1]=309
for k in ['D01','D02','D03','D04']:p[k][-1][1]=119.7981
for k in ['C01','C02']:p[k][0][0]=-168.817
for k in ['A20','A21','A22']:p[k][-1][2]=-536.7004
for k in ['P03','P04']:p[k][0][1]=-17.4361
for k in ['A31','A32','C01','C02']:p[k][-1][2]=-535.954
for k in ['P01','P02']:p[k][-1]=[p[k][-1][0],-9.4544,-548.6475]
p['P05'][0][0]=-155.65
p['P05'][-1]=[-202.4,-45.3681,-575.5254]
for k in ['H01','H02','H03','H04','H05','H06','H07']:p[k][-1][1]=213.798
# Motor connector frame, bay headers, USB and CAN jack shells
json.dump(b,open(base/'mock.json','w'));json.dump(ports,open(base/'port.json','w'));json.dump(p,open('nseed3.json','w'))
s=Path('native2.py').read_text().replace(" if k=='Z4':m[1:4]=1."," if k=='Z4':m[1:4]=1.\n if k in ['A10','A11','A12','A20','A21','A22','A04','A03','A02','A01','A32','A31','C01','C02','D10','D11','D12','P01','P02','P03','P04','S10','S11']:m[1:3]=1.;m[-3:-1]=1.")
s=s.replace("   if delta>.38:continue","""   if delta>.38:continue
   if j*ds<4 and k in ('A01','A02','A03','A04','C01','C02','P03','P04','D01','D02','D03','D04','D10','D11','FL1','FL2','FL3','FL4','FR1','FR2','FR3','FR4'):continue
   if (len(p)-1-j)*ds<4 and k in ('A01','A10','A11','A12','A20','A21','A22','D01','D02','D03','D04','C01','C02','A31','A32','P01','P02'):continue""")
Path('native3.py').write_text(s)
