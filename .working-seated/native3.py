from revised import *
from scene import nearest,audit
from collections import defaultdict
from scipy.sparse import coo_matrix,vstack,eye
from scipy.sparse.linalg import spsolve
import time
make()
boxes=json.load(open('../.working-native/mock.json'));ports=json.load(open('../.working-native/port.json'))
def newpath(k,x):
 o=R[k];s,w,r=rounded(x,o['bend'])
 if r<o['diameter']*.535+.02:return False
 o.update(path=x,points=w,radius=r,segments=s,length=np.linalg.norm(np.diff(w,axis=0),axis=1).sum())
 return True
if len(sys.argv)>1 and sys.argv[1]!='orig':
 for k,path in json.loads(Path(sys.argv[1]).read_text()).items():
  if not newpath(k,vec(path)):print("REVERT",k)
ids=[k for k in R if not k.startswith(('H','M')) and k!='P05']
N=len(ids)
start={};size=0;mass={}
for k in ids:
 start[k]=size
 q=R[k]['path']
 m=np.ones_like(q)
 m[0]=m[-1]=0.
 if k.startswith('FL'):
  m[:5]=0
  m[5:11,1]=.01
 if k.startswith('D0'):m[5:7]=0
 if k.startswith('A2'):m[3:5,:2]=.06
 if k.startswith('FR'):m[2:4,0]=.05
 if k in ('K01','K02','K03','K04','K05'):m[1]=.1
 if k in ('A01','A35','A33','A34'):m*=.2
 if k in ('Z0','F01','P01','P02'):m[1]=0.
 if k=='PU1':m[1]=0;m[2:6,:2]=.76
 if k.startswith('D0'):m[1]=.1
 if k in ('S01','F00'):m[1]=0
 if k in ["F00","F01","F02","K01","Z0","Z1","S01","K02","K03","K04","K05","PU2"]:m[1]=0.
 if k in ["PU1","K01"]:m[-2]=0.
 if k not in "D10 D11 D12 V01 V02 E00 E01 K04 K05 F00 F01 F02 F10 F11 F12 S01 S10 S11 S12 A02 A03 A04 A10 A11 A12 A20 A21 A22 A33 A34 A35 A36 A31".split():m*=0
 if k in ['P01','P02']:m[1:3]=1.
 if k in ['P03','P04']:m[-4:-1]=1.
 if k.startswith(('FL','FR')):m[-4:-2]=1.
 if k=='Z4':m[1:4]=1.
 if k in ['A10','A11','A12','A20','A21','A22','A04','A03','A02','A01','A32','A31','C01','C02','D10','D11','D12','P01','P02','P03','P04','S10','S11']:m[1:3]=1.;m[-3:-1]=1.
 
 if k in ['F00','F01','F02','K04','K05','S01']:m[:-4]=0.
 if k in ['A20','A21','A22']:m[4:]=0.
 if k in ['V01','V02']:m[3:]=0.
 if k in ['S10','S11']:m[2:-4]=0.
 if k=='D12':m[6:-2]=0
 if k in ['A31']:m[4:]=0.
 if k in ['A02','A03','A04']:m[:-4]=0.
 if k in ['A33','A34']:m[1:3]=0.
 mass[k]=m
 size+=q.size
def grad(k,p,direction):
 q=R[k]['path'];a=q[:-1];v=q[1:]-a
 t=np.clip(np.sum((p-a)*v,axis=1)/np.sum(v*v,axis=1),0,1)
 j=np.linalg.norm(p-a-v*t[:,None],axis=1).argmin()
 coeff=(direction*np.array([[1-t[j]],[t[j]]])*mass[k][j:j+2]).ravel()
 return list(range(start[k]+3*j,start[k]+3*j+6)),coeff.tolist()
def iteration(step):
 points=[];sizes=[];ds=.83 if step<12 else .57
 v=[];radi={k:R[k]['diameter']/2 for k in ids}
 for k in ids:
  p=detailed(R[k],ds)
  points.append(p);sizes.append(len(p))
  v.append(np.gradient(p,axis=0))
 ps=np.concatenate(points);vel=np.concatenate(v);vel/=np.linalg.norm(vel,axis=1)[:,None]
 which=np.repeat(np.arange(N),sizes);rads=np.array(list(radi.values()))[which]
 rows=[];cols=[];vals=[];right=[]
 def constraint(ix,w,gap,f=1):
  rows.extend([len(right)]*len(ix));cols.extend(ix);vals.extend([a*f for a in w]);right.append(f*gap)
 bad=[];pen=.28;goal=.365
 # Include multiple independent local crossings per pair.
 i,j=cKDTree(ps).query_pairs(5.48,output_type='ndarray').T
 filt=(which[i]!=which[j]);i=i[filt];j=j[filt]
 vecs=ps[i]-ps[j];dist=np.linalg.norm(vecs,axis=1);gap=dist-rads[i]-rads[j]
 visits=defaultdict(list)
 I=np.nonzero(gap<goal)[0]
 for b in I[np.argsort(gap[I])]:
  l,m=i[b],j[b];k1,k2=ids[which[l]],ids[which[m]]
  if set((k1,k2)) in [set(['PU1','PU2']),set(['K01','K02']),set(['K01','K03']),set(['K01','K04']),set(['K01','K05'])]:continue
  pair=(k1,k2)
  if any(abs(l-u)*ds<9 and abs(m-v)*ds<9 for u,v in visits[pair]):continue
  visits[pair].append((l,m))
  diff=ps[l]-ps[m];n=np.cross(vel[l],vel[m]);h=unit(diff)
  if np.linalg.norm(n)>.19 and l>0 and m>0 and m<len(ps)-1 and which[l]==which[l+1]==which[l-1] and which[m]==which[m-1]==which[m+1]:
   n=unit(n);h=n if n@h>=0 else -n
  x1,u1=grad(k1,ps[l],h);x2,u2=grad(k2,ps[m],-h)
  constraint(x1+x2,u1+u2,min(3.7,goal-gap[b])+.01)
  if gap[b]<.075:bad.append((k1,k2,round(float(gap[b]),2),tuple(np.round(ps[l]).astype(int).tolist())))
 # Deck clearance and registered nearby solids
 obs=[]
 for k,p in zip(ids,points):
  if mass[k].max()==0:continue
  for obj,(name,mn,mx) in boxes.items():
   delta=np.maximum(p-vec(mx),vec(mn)-p)
   idx=delta.argmax(axis=1);dist=delta.max(axis=1)-radi[k]
   if k+'-0' in ports and ports[k+'-0'][0]==obj:dist[:int(6/ds)+2]=100
   if k+'-1' in ports and ports[k+'-1'][0]==obj:dist[-int(6/ds)-2:]=100
   if k=='A35' and obj=='J6' or k=='A36' and obj=='J7':continue
   if dist.min()<.4:
    j=dist.argmin();a=idx[j];n=np.eye(3)[a]*(1 if p[j,a]>(mx[a]+mn[a])/2 else -1)
    x,v=grad(k,p[j],n);constraint(x,v,min(3,.36-dist[j]),2.)
    if dist[j]<.08:obs.append((k,obj,round(dist[j],2),p[j].round(1).tolist()))

  hits=[]
  for j in range(1,len(p)-1,2 if step<10 else 1):
   x=p[j];u,name,target=nearest(x);delta=u-radi[k]
   if delta>.38:continue
   if j*ds<4 and k in ('A01','A02','A03','A04','C01','C02','P03','P04','D01','D02','D03','D04','D10','D11','FL1','FL2','FL3','FL4','FR1','FR2','FR3','FR4'):continue
   if (len(p)-1-j)*ds<4 and k in ('A01','A10','A11','A12','A20','A21','A22','D01','D02','D03','D04','C01','C02','A31','A32','P01','P02'):continue
   if j*ds<4 and k in ('PU1','B01','B02','Z2','Z3','Z4','A32','A33','A34'):continue
   if (len(p)-1-j)*ds<2 and k in ('PU2','P01','P02','P03','P04'):continue
   n=unit(x-target)
   if name[:2] in ('01','02','03','04') and -509.01<x[2]<-507.1 and abs(target[2]+508)<.01:n=np.array([0,0,-1.])
   hits.append((delta,j,n,name))
  old=[]
  for gap0,j,n,name in sorted(hits,key=lambda row:row[0]):
   if any(abs(j-u)*ds<6 and n@v>.5 for u,v in old):continue
   old.append((j,n));x,v=grad(k,p[j],n);constraint(x,v,.33-gap0,1.8)
   if gap0<.07:obs.append((k,name[:7],round(gap0,2),tuple(p[j].round(1).tolist())))
  for j,x0 in enumerate(R[k]['path']):
   if x0[2]>-509.35-radi[k] and x0[2]<-505:
    constraint([start[k]+j*3+2],[-mass[k][j,2]],max(0.,508.27+radi[k]+x0[2]),1.2)
 A=coo_matrix((vals,(rows,cols)),shape=(len(right),size)).tocsr()
 dx=spsolve(A.T@A+.032*eye(size,format='csr'),A.T@np.array(right))
 failed=[]
 for k in ids:
  q=R[k]['path'];dq=dx[start[k]:start[k]+q.size].reshape(q.shape)*mass[k]
  if np.max(abs(dq))<1e-7:continue
  for t in [.84,.47,.2,.07]:
   if newpath(k,q+t*np.clip(dq,-3.5,3.5)):break
  else:failed.append(k)
 print(step,len(bad),len(obs),failed,bad[:3],obs[:2],flush=True)
 if step%3==0 or not bad:
  Path('log'+tag).write_text('\n'.join(map(str,bad+obs)))
 return len(bad)+len(obs)
tag=sys.argv[2] if len(sys.argv)>2 else '1'
for st in range(27):
 t=iteration(st)
 Path(tag+'.json').write_text(json.dumps({k:o['path'].round(5).tolist() for k,o in R.items()},indent=0))
 if t==0 and st>=4:break
pack('view'+tag+'.json')
