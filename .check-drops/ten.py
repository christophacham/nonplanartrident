from rout import *
from scipy.sparse import coo_matrix,eye
from scipy.sparse.linalg import spsolve
from collections import defaultdict
P,I,T=fixed()
if len(sys.argv)>1:
 for k,v in json.load(open(sys.argv[1]+'.json')).items():X[k]=np.array(v)
ends["K04"]+=1
free={};n=0
for k in active:
 m=np.zeros_like(X[k],int)-1
 m[locks[k]:ends[k]]=np.arange(n,n+3*(ends[k]-locks[k])).reshape(-1,3)
 n=m.max()+1;free[k]=m
 if k=="K04":m[10:12]=-1
def grad(k,p,r):
 a=X[k][:-1];b=np.diff(X[k],axis=0)
 t=np.clip(((p-a)*b).sum(1)/(b*b).sum(1),0,1)
 j=np.argmin(np.linalg.norm(p-a-b*t[:,None],axis=1))
 return [(l,w)for l,w in zip(free[k][j:j+2].ravel(),np.r_[r*(1-t[j]),r*t[j]])if l>=0]
def step(it,ds):
 A=[];b=[];bad=[];c=[];tags=[]
 def add(l,target):
  if l:
   A.extend([(len(b),col,w)for col,w in l]);b.append(target)
 for k in active:
  path=rounded(update(k),ds)
  c.extend(path);tags.extend([k]*len(path))
  obs=[]
  for i,p in enumerate(path):
   if i*ds<2 or p[2]>-504 or i>len(path)-14:continue
   g,name,pt=nearest(p);gap=g-rad[k]
   if gap<.26:obs.append((gap,i,(p-pt)/max(g,.0001),name))
  visited=[]
  for gap,i,u,name in sorted(obs,key=lambda e:e[0]):
   if any(abs(i-j)*ds<5 and h@u>.55 for h,j in visited):continue
   visited.append((u,i));add(grad(k,path[i],u),.26-gap)
   if gap<.08:bad.append([k,name[:11],round(gap,3),*path[i].round(2)])
 c=np.array(c);tags=np.array(tags);rt=np.array([rad[k] for k in tags]);tc=cKDTree(c)
 a=tc.sparse_distance_matrix(T,6,output_type='coo_matrix')
 for i,j,dist,points,types,rr in [(a.row,a.col,a.data,P,I,np.array([rad[k] for k in I])),(None,None,None,c,tags,rt)]:
  if i is None:
   i,j=tc.query_pairs(3.1,output_type='ndarray').T
   dist=np.linalg.norm(c[i]-c[j],axis=1)
  #
  diff=dist-rt[i]-rr[j]
  if types is I:diff-=np.isin(types[j],["A31","A32","A36"])*2.05
  ix=np.where((tags[i]!=types[j])&(diff<.2))[0];seen=defaultdict(list)
  for l in ix[np.argsort(diff[ix])]:
   m,o=i[l],j[l];k,h=tags[m],types[o]
   if any(abs(m-y)*ds<6 for y in seen[k,h]):continue
   seen[k,h].append(m)
   u=(c[m]-points[o])/max(dist[l],.001)
   ls=grad(k,c[m],u)
   if h in active:ls+=grad(h,points[o],-u)
   add(ls,.20-diff[l])
   if diff[l]<.08:bad.append([str(k),str(h),round(diff[l],3),*c[m].round(2)])
 print(it,len(bad),bad[:2],flush=True)
 if A:
  rows,cols,values=zip(*A)
  mat=coo_matrix((values,(rows,cols)),shape=(len(b),n)).tocsr()
  delta=np.r_[spsolve(mat.T@mat+.035*eye(n,format='csr'),mat.T@b),0.]
  for k in active:X[k]+=.82*np.clip(delta[free[k]],-2.8,2.8)
 Path(tag+'.bad').write_text('\n'.join(str(a) for a in bad))
 Path(tag+'.json').write_text(json.dumps({k:v.tolist()for k,v in X.items()}))
 return len(bad)
tag=sys.argv[2] if len(sys.argv)>2 else "two"
for i in range(22):
 if step(i,.65 if i<6 else (.36 if i<15 else .19))==0 and i>14:break
