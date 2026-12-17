from setup import *
import csv,html
init('n4')
base=Path('../.working-native')
old=json.load(open('kit/Source/Inspection paths.json'));raw=json.load(open('kit/Source/Controls.json'))
grp={'Supply and bed':['A01','A02','A03','A04','A10','A11','A12','A20','A21','A22','A31','A32','A33','A34','A35','A36'],'Controller power':['D01','D02','D03','D04','D10','D11','D12','C01','C02','B01','B02'],'Pi and display':['P01','P02','P03','P04','P05','PU1','PU2'],'Motion':['M01','M02','Z0','Z1','Z2','Z3','Z4'],'Bay fans':['V01','V02']+['F'+d+str(j)for d in ['L','R']for j in range(1,5)],'Blowers and servo':['M06','M07','M08','F00','F01','F02','F10','F11','F12','E00','E01','M03','S01','S10','S11','S12'],'Toolhead and CAN':['M04','K01','K02','K03','K04','K05']+['H0'+str(j)for j in range(1,8)]}
assert len(set(sum(grp.values(),[])))==80
def controls(o):
 p=[]
 for w in o['path']:
  if len(p) and np.linalg.norm(w-p[-1])<.00001:continue
  if len(p)>1 and unit(w-p[-1])@unit(p[-1]-p[-2])>.999999:p.pop()
  p.append(w)
 q=[[*p[0],0.]]
 for i,(a,b,c) in enumerate(zip(p,p[1:],p[2:])):
  t=np.arccos(np.clip(unit(a-b)@unit(c-b),-1,1));rad=min(o['bend'],np.linalg.norm(a-b)*(.97 if i==0 else .43)*math.tan(t/2),np.linalg.norm(c-b)*(.97 if i+3==len(p)else .43)*math.tan(t/2))
  if t>pi-.002:continue
  q.append([*b,rad])
 q.append([*p[-1],0.])
 return np.round(q,5).tolist()
data={n:[[k,R[k]['diameter'],R[k]['color'],R[k]['label'].replace('reservation','signal').replace(' to driver zone',' to driver interface').replace(' allowance','').replace(' reference',''),controls(R[k])]for k in L]for n,L in grp.items()}
(base/'groups.json').write_text(json.dumps(data))
(base/'ties.json').write_text(json.dumps([[o['id'],o['points'][0],o['label']]for o in old if o['group'] in ['Deck hex','Deck bridge','Frame slot','Pi rest']]))
pack(str(base/'native.json'))
print(len(json.loads((base/'ties.json').read_text())))
