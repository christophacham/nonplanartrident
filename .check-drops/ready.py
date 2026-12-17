from rout import *
from collections import Counter
out=src.parent/'Direct cable drops'
out.mkdir(exist_ok=True)
for k,v in json.load(open(sys.argv[1]+'.json')).items():X[k]=np.array(v)
old=next(src.glob('68*'))
data=list(csv.reader(open(old)))
new=[];paths={k:np.round(update(k),5) for k in active}
tags={'K02':'HX484','K03':'HX484','K04':'HX344','K05':'HX344','HX344':'USB1 K04 K05','EV1':'HX485 HX458','EV2':'HX485 HX458','HX441':'RP RN','HX415':'EC1 EC2','HX458':'EV1 EV2','HX485':'EV1 EV2','HX484':'C02 K02 K03','HX456':'M0A1 M0A2 M0B1 M0B2 LP LN','LP':'HX456 HX453 HX398 HX390','LN':'HX456 HX453 HX398 HX390'}
for row in data:
 k=row[1]
 if k in tags:row[2]=tags[k]
 if k not in active:new.append(row);continue
 if row[5]!='0':continue
 for j,p in enumerate(paths[k]):
  new.append(row[:5]+[str(j)]+[str(z)for z in p]+['0','0'])
with open(out/old.name,'w')as f:csv.writer(f).writerows(new)
n=0
for c in ''.join('|'.join(z)for z in new):n=(n*31+ord(c))%2**32
print(len(new),n)
P,I,T=fixed()
length=lambda p:np.linalg.norm(np.diff(p,axis=0),axis=1).sum()
table=[];allp={k:rounded(a,.085)for k,a in paths.items()}
for k,p in allp.items():
 a=paths[k];dis=np.linalg.norm(np.diff(a[:,:3],axis=0),axis=1)
 v=np.diff(a[:,:3],axis=0)/dis[:,None]
 trim=np.r_[0,a[1:-1,3]*np.tan(.5*np.arccos(np.clip((v[:-1]*v[1:]).sum(1),-1,1))),0]
 assert (dis-trim[1:]-trim[:-1]).min()>-1.e-4
 h=[(g-rad[k],t,q)for q in p[18:-18]for g,t,pt in [nearest(q)]]
 b=min(h,key=lambda e:e[0])
 ds=T.sparse_distance_matrix(cKDTree(p),4,output_type='coo_matrix')
 dd=ds.data-np.array([rad[j]for j in I[ds.row]])-rad[k];l=dd.argmin()
 m=min(((cKDTree(q).query(p)[0].min()-rad[k]-rad[j],j) for j,q in allp.items()if j!=k))
 c=length(rounded(R[k],.1));e=length(p);print(k,'hardware',b[1],round(b[0],3),'fixed',I[ds.row[l]],round(dd[l],3),'new',m[1],round(m[0],3),'shorter',round(c-e,1))
 table.append([k,net[k]['From Ref'],net[k]['To Ref'],round(c,1),round(e,1),round(c-e,1),round(a[1:-1,3].min(),2),round(b[0],3),round(min(m[0],dd[l]),3),next(q[2]for q in new if q[1]==k)])
with open(out/'Route comparison.csv','w')as f:
 w=csv.writer(f);w.writerow(['Wire','Source','Destination','Before mm','New mm','Reduction mm','Minimum CAD radius mm','Sampled gap to hardware mm excluding 1.5 mm at ends','Sampled wire gap mm','Retained tie IDs']);w.writerows(table)
print('saved',sum(r[5]for r in table))
