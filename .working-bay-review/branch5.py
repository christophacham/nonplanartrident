from concept5 import *
from collections import defaultdict
import csv
source=Path('../.working-full/kit')
dest=Path('branch')
def read(n):return list(csv.reader(open(source/n,encoding='utf-8-sig')))
def save(n,rows):
 with open(dest/n,'w',newline='',encoding='utf-8') as f:csv.writer(f).writerows(rows)
s=Path('../.working-native/prepare.py').read_text()
exec('def controls'+s.split('def controls')[1].split('data={n:')[0])
n='67 R2 from-to.csv';g='68 R2 channels.csv'
net=read(n);geo=read(g)
out=[net[0]];orig=defaultdict(list)
for row in geo[1:]:orig[row[1]].append(row)
tags={'J5L':'W2780','J5N':'W2782','J5P':'W2783'}
chan=[geo[0]]
remove=['HX046','HX102','HX262','HX347','HX494','HX495']
for row in net[1:]:
 k=row[0]
 if k=='A35':continue
 for i in [1,3]:
  if row[i]=='J1':row[i]='W24V' if k in ('D10','V01','EV1','K04') else 'W0V'
  elif row[i] in tags:row[i]=tags[row[i]]
 out.append(row)
 if k not in handles:chan.extend(orig[k]);continue
 a,r=handles[k]
 q=controls({'path':a,'bend':r})
 if k in prefixes:
  j=19 if k.startswith('K') else 14
  q=[list(map(float,t[6:10]))for t in orig[k][:j]]+q[1:]
 t=orig[k][0][:5]
 t[2]=' '.join(i for i in t[2].split() if i not in remove) or 'Free'
 if k in ['D10','D11']:t[2]='TD130 TD276'
 if k=='D12':t[2]='Free'
 for j,p in enumerate(q):chan.append(t+[j]+p+[0,0])
 assert len(q)>=3 and min(x[3]for x in q[1:-1])>float(t[3])/2
for row in geo[1:]:
 if row[0] not in ('Strap','Mock','Plug'):continue
 if row[1] in remove+['J1','J5L','J5N','J5P','J6']:continue
 if row[1]in ('TD130','TD276'):row[2]=row[2].replace('D12','D10 D11')
 chan.append(row)
assert len(out)==86 and len(set((a[i],a[i+1])for a in out[1:]for i in (1,3)))==170
assert set(a[1]for a in chan[1:] if a[0] not in ('Strap','Mock','Plug'))==set(a[0]for a in out[1:])
print('changed',len(handles),'wire IDs',len(out)-1,'channel rows',len(chan)-1)
save(n,out);save(g,chan)
