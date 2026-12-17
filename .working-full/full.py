from routes import *
from collections import Counter,defaultdict
import csv
original=json.load(open('../.working-native/groups.json'))
names={k:n for _,rs in original.items() for k,od,c,n,p in rs}
tieM={a['Wire ID']:a['Existing tie IDs'].split()for a in csv.DictReader(open('../outputs/R2 250/Native wiring/Endpoint register.csv',encoding='utf-8-sig'))}
G=['Input and bed','DC and sensors','Pi and display','Motion','Bay fans','Cooling','Toolhead CAN','Toolhead local']
pending='Confirm terminal and protection'
def create():
 fromRun('it2')
 raw=R.copy();R.clear()
 def run(k,ix,src,dst,remark='Check physical connector',base=None,points=None,od=None,col=None,bt=None,ties=None,name=None):
  if base is None:base=[k]
  if type(base)==str:base=[base]
  x=raw[base[0]]
  if points is None:points=linked(*base)
  add(k,G[ix],name or names.get(base[-1],k),col or x['key'],od or x['diameter'],points,bt or x['bend'],frompins=src.split('.'),topins=dst.split('.'),note=remark,ties=ties if ties!=None else sum((tieM[l]for l in base),[]))
 def linked(*ids):
  a=raw[ids[0]]['path'].tolist()
  for b in ids[1:]:
   z=raw[b]['path'].tolist()
   assert np.linalg.norm(vec(a[-1])-vec(z[0]))<.001
   a+=z[1:]
  return vec(a)
 for k,(f,t) in zip(('A01','A02','A03','A04','A10','A11','A12','A20','A21','A22','A31','A32','A33','A34','A35','A36'),[
 ('INLET.L','SWITCH.IN'),('SWITCH.OUT','J5L.IN'),('INLET.N','J5N.IN'),('INLET.PE','J5P.IN'),('J5L.MAIN','PS24.L'),('J5N.MAIN','PS24.N'),('J5P.MAIN','PS24.PE'),('J5L.AUX','PS5.L'),('J5N.AUX','PS5.N'),('J5P.AUX','PS5.PE'),('J5L.HEAT','SSR.LOADIN'),('BED.L','SSR.LOADOUT'),('BED.N','J5N.HEAT'),('BED.PE','J5P.BED'),('J5P.FRAME','J6.PE'),('J5P.PLATE','J7.PE')]):run(k,0,f,t,pending)
 for k,(f,t) in zip(['D01','D02','D03','D04','D10','D11','D12','C01','C02','B01','B02'],[('PS24.V1','OCTPWR.V'),('PS24.G1','OCTPWR.G'),('PS24.V2','OCTMOT.V'),('PS24.G2','OCTMOT.G'),('PS24.V3','J1.VIN'),('PS24.G3','J1.GIN'),('J8.GCOM','J1.GCOM'),('HE1.V','SSR.CTRLP'),('HE1.SW','SSR.CTRLN'),('BED.TA','TB.A'),('BED.TB','TB.B')]):run(k,1,f,t,'Terminal numbering and distribution provisional' if k.startswith('D')else 'Verify relay markings or sensor plug')
 for k,f,t in [('P01','J8.PIV','PI5.P2'),('P02','J8.PIG','PI5.P6'),('P03','DISPLAY.V','J8.LCDV'),('P04','DISPLAY.G','J8.LCDG'),('P05','LCDDSI.FLEX','PIDSI.FLEX')]:run(k,2,f,t,'Preterminated flex envelope' if k=='P05' else 'Header feed envelope and current sharing require verification')
 run('USB1',2,'PIUSB.REST','OCTUSB.DATA','Cable continuation from USB 1 in studio 52',base=['PU1','PU2'],name='Pi to Octopus USB data')
 q=R['A02'];path=np.delete(q['path'],4,0)
 seg,pts,rad=rounded(path,6)
 q.update(path=path,segments=seg,points=pts,length=np.linalg.norm(np.diff(pts,axis=0),axis=1).sum(),radius=rad)
 # Individual coils with matched parallel transport in the former motor envelopes
 for n,base in enumerate([['M01','Z0'],['M02','Z1'],['Z2'],['Z3'],['Z4'],['H07']]):
  p=linked(*base);s=n==5
  orig=raw[base[0]];bx=['DRIVEB','DRIVEA','ZLEFT','ZREAR','ZRIGHT','NEBULA'][n];end=['MOTOR0','MOTOR1','MOTOR2A','MOTOR3','MOTOR4','SHTMOT'][n]
  for j,tag in enumerate(['A1','A2','B1','B2']):
   a=(-1 if j%2==0 else 1);b=(-1 if j<2 else 1)
   delta=[a*.415,0,b*.415]if s else[a*.77,b*.77,0]
   q=offset(p[::-1],delta)[::-1]
   if n in [2,3,4]:q[0,1]=p[0,1]
   run(('EX' if s else 'M'+str(n))+tag,7 if s else 3,bx+'.'+tag,end+'.'+tag,'Logical phase labels only. Confirm actual motor coil pairing and plug order',base,q,.735 if s else 1.22,['red','sky','green','black'][j],name=bx+' '+tag)
 for j in range(2):run('V0'+str(j+1),4,'J1.BAY'+('V'if j==0 else 'G'),'BAY.'+('V'if j==0 else 'G'),'Manual controller footprint only')
 for side in ['L','R']:
  for n in range(1,5):
   k='F'+side+str(n);suffix='P' if n%2 else 'N'
   run(k,4,'BAY'+side+('R' if n<=2 else 'F')+'.'+suffix,'BAY.'+side+str(n),'Confirm actual controller outputs')
 for j,k in enumerate(active):
  i=j//2;tag='P' if j%2==0 else 'N'
  if i<=1:src=('LEFT'if i==0 else'RIGHT')+'12032.'+tag;dst='FAN'+str(i+1)+'.'+tag
  elif i==2:src='ECOIN.'+tag;dst='FAN0.'+tag
  else:src='ECODC.'+tag;dst='J1.ECO'+tag
  ties=[['HX453','HX398','HX390'],['HX441'],['HX405','HX415'],[]][i]
  run(k,5,src,dst,'24 V two-wire. Header provisional pending running and startup current'if i<2 else 'Eco onboard driver. Check polarity and connector order',k,ties=ties,name=['Left 12032','Right 12032','Eco fan control','Eco 24 V input'][i]+' '+tag)
 # Four wires leave the existing moving 42 umbilical together and fan out at HX485
 p=linked('M04','K01')
 for j,k in enumerate(['K02','K03','K04','K05']):
  v=raw[k]['path'];q=offset(p[::-1],v[0]-p[-1])[::-1]
  run(k,6,'CAN42.'+['H','L','V','G'][j],['OCTCAN.H','OCTCAN.L','J1.THV','J1.THG'][j],'Fixed segment at 42. Verify CAN continuity and RJ11 pin order',['M04','K01',k],np.vstack([q,v[1:]]),raw[k]['diameter'],raw[k]['key'],bt=5.5)
 for k,f,t in [('H01','HEATER.A','SHTHE.A'),('H02','HEATER.B','SHTHE.B'),('H04','HOTFAN.P','SHTFAN.P'),('H05','HOTFAN.N','SHTFAN.N'),('H06','PROBE.LEAD','SHTPROBE.LEAD')]:run(k,7,f,t,'Verify sensor model and pinout. Jacket envelope'if k=='H06' else 'Confirm toolboard revision and keyed connector')
 for j in range(2):
  tag=['A','B'][j];p=offset(raw['H03']['path'],[.218*(1-2*j),0,0])
  run('H03'+tag,7,'HOTNTC.'+tag,'SHTTEMP.'+tag,'Paired conductors inside sensor envelope','H03',p,.375,['green','white'][j],name='Hotend sensor '+tag)
 return R
if __name__=='__main__':
 create()
 print('ROUTES',len(R),Counter(o['group']for o in R.values()))
 print('hits',pairs(.015)[:26])
 print('min radius',[(k,round(o['radius'],3)) for k,o in R.items() if o['radius']<o['diameter']*.6])
