from rout import *
for k,v in json.load(open(sys.argv[1]+'.json')).items():X[k]=np.array(v)
from recheck import tie
for k in active:
 a=rounded(update(k),.15)
 tree=cKDTree(a)
 h=[]
 for j in R:
  if not j.startswith(('HX','TD','TLF')):continue
  if tree.query(R[j][0][:3])[0]>18:continue
  t=tie(j);p=t.vertices
  # estimate weave centre and long axis normal
  y=p[p[:,2]<-508,:2];c=(y.max(0)+y.min(0))*.5
  u=np.linalg.eigh(np.cov(y.T))[1][:,1]
  m=(a[:,:2]-c)@u;d=(a[:,:2]-c)@u[::-1]*1
  d=(a[:,:2]-c)@(u[::-1]*[-1,1])
  ii=np.where((abs(d)<.18)&(abs(m)<4.7)&(a[:,2]<-508)&(a[:,2]>t.bounds[0,2]+1))[0]
  if len(ii):h.append(j)
 gaps=[]
 for j in ids:
  if j[0]!='A':continue
  w=rounded(R[j],.16);ds=tree.query(w)[0]-rad[j]-rad[k]
  if min(ds)<4.5:gaps.append([j,round(min(ds),2),w[ds.argmin()].round().tolist()])
 print(k,h,gaps)
