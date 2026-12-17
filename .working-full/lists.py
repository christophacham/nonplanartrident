from full import *
import shutil
create()
out=d/'kit';out.mkdir(exist_ok=True)
def write(file,hd,rows):
 with (out/(file+'.csv')).open('w',encoding='utf8',newline='')as f:
  w=csv.writer(f,lineterminator='\r\n');w.writerow(hd);w.writerows(rows)
s=Path('../.working-native/prepare.py').read_text()
exec('def controls'+s.split('def controls')[1].split('data={n:')[0])
table=[];axes=[];regs=[];clipmap=defaultdict(list);check=[];counts=Counter()
cols=['Class','ID','Label','OD','Color','Index','X','Y','Z','Radius','Y2','Z2']
keys=defaultdict(list)
for k,o in R.items():
 a=controls(o);fr,fp=o['frompins'];to,tp=o['topins']
 c=o['color']
 if o['key']=='earth':c='#37B538'
 table.append([k,fr,fp,to,tp,o['diameter'],c])
 s=o['segments'];l0=np.linalg.norm(s[0][1]-s[0][0]);l1=np.linalg.norm(s[-1][-1]-s[-1][-2])
 steps=' '.join(o['ties']) or 'Free'
 for i,pt in enumerate(a):
  axes.append([o['group'],k,steps,o['diameter'],c,i,*pt,0,0])
 for t in o['ties']:clipmap[t].append(k)
 for t in (fr,to):counts[t]+=1
 for ref,pin,side,pt in [(fr,fp,'From',a[0]),(to,tp,'To',a[-1])]:
  keys[ref].append(pin)
  regs.append([ref,pin,k,side,*pt[:3],o['note']])
 check.append([k,o['group'],o['label'],fr,fp,to,tp,steps,round(o['length'],2),round(o['radius'],2),o['note']])
assert len(set((r[0],r[1])for r in regs))==len(regs)
# Retain the physical straps, including TU2 on the original USB sleeve.
for i,(k,pt,s) in enumerate(json.load(open('../.working-native/ties.json'))):
 if k not in clipmap and k!='TU2':continue
 label=' '.join(clipmap.get(k,['USB1 rest in 52']))
 axes.append(['Strap',k,label,0,'tie',0,*pt,0,0,0])
for k,(name,lo,hi) in json.load(open('../.working-native/mock.json')).items():
 if k in ['J2','J3']:continue
 if k=='J6':hi[2]=-516
 axes.append(['Mock',k,name,0,'gold',0,*lo,*hi])
for i,(name,lo,hi) in enumerate(json.load(open('../.working-native/plugs.json'))):
 if name.startswith('S12'):continue
 if name.startswith(('F10','F11','F12')):
  n=int(name[:3][-1])
  y=[189.87,196.22,183.52][n]
  name=['LP LN FAN1 left','RP RN FAN2 right','EC1 EC2 FAN0 Eco'][n]
  lo[1]=round(y-2.71,4);hi[1]=round(y+2.71,4)
 if name.startswith('K02'):name='K02 K03 Octopus CAN'
 if name.startswith('PU2'):name='USB1 Octopus'
 axes.append(['Plug','PL'+str(i+1),name,0,'plug',0,*lo,*hi])
write('67 R2 from-to',['Wire ID','From Ref','From Pin','To Ref','To Pin','Diameter','Color'],table)
write('68 R2 channels',cols,axes)
write('Pin register',['Ref','Logical pin','Wire ID','Side','X mm','Y mm','Z mm','Verification'],sorted(regs))
write('Route register',['Wire ID','Circuit','Function','From','From pin','To','To pin','Existing tie IDs','Guide length mm','Smallest CAD radius mm','Verification'],check)
pack(d/'paths.json')
print(len(table),len(counts),len(regs),len(axes),len(clipmap))
print({k:n for k,n in keys.items()if len(n)>=4})
print('min legs',[(r[0],r[9])for r in check if r[9]<.75])
