import pickle,csv,collections,numpy as np
from pathlib import Path
out=Path('../outputs/R2 250/M3 audit')
out.mkdir(exist_ok=True)
s=pickle.load(open('../.working-arms/truss/install/main.pkl','rb'))[0]
rows=[];nuts=[];bolts=[]
for i,(j,m,n,b) in s.items():
 if 'M5' not in n[-1]:continue
 group=n[2].split(' <')[0];name=n[-1].split(':')[0];ctr=(b[:3]+b[3:])/2
 k='T-nut' if 'T-nut' in name else 'Insert' if 'Heat' in name else 'Spacer' if 'Spacer' in name else 'Screw'
 if k=='Screw':bolts.append((i,ctr,n[-3],name,b))
 if k=='T-nut':nuts.append((i,ctr,group,b))
 rows.append(['Shared',group,k,name,n[-3],i,*ctr.round(3)])
print(collections.Counter((a[1],a[2]) for a in rows))
for i,c,g,b in nuts:
 a=np.argmin(b[3:]-b[:3]);vals=[(np.linalg.norm(d-c),j,n,k)for j,d,n,k,h in bolts if np.argmax(h[3:]-h[:3])==a and np.linalg.norm(np.delete(d-c,a))<3.1]
 print(i,g[:2],c.round(1),str(min(vals)[1:])[:75] if vals and min(vals)[0]<22 else '--')
for file,mode in [('h.txt','Hybrid V2'),('fit.log','R2 mounts')]:
 for l in Path('../.work-bed-select/'+file).read_text().splitlines():
  if file=='fit.log' and not l.startswith('part '):continue
  if 'M5' not in l or 'Cover - M5' in l:continue
  a=l.split();j=int(file=='fit.log')
  n=' '.join(a[j+1:-6-(1-j)])
  c=np.array(a[-6:],float).reshape(2,3).mean(0)
  k='T-nut' if 'nut' in n.lower() else 'Insert' if 'Heat' in n else 'Ball' if 'ball' in n else 'Standoff' if 'hex' in n else 'Screw'
  g='WAGO 412' if 'WAGO' in n else 'WAGO 413' if '413' in n else 'Cable stay' if 'Stay' in n else 'T joint' if 'T joint' in n else 'Lift'
  rows.append([mode,g,k,n,'20' if j==0 else '20A',a[j],*c.round(3)])
with open(out/'M5 register.csv','w')as f:
 w=csv.writer(f);w.writerow(['Configuration','Group','Type','CAD name','Parent','Reference index','Box centre X mm','Y mm','Z mm']);w.writerows(sorted(rows,key=lambda a:(a[2]!='T-nut',a[0],a[1])))
print(collections.Counter((a[0],a[2])for a in rows))
