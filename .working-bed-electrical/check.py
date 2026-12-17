from plan import *
from collections import defaultdict
c=defaultdict(list);dia={}
for t in csv.DictReader(open('../.working-bay-review/branch/68 R2 channels.csv')):
 if t['Class'] in ('Plug','Mock','Strap'):continue
 c[t['ID']].append([float(t[k]) for k in ['X','Y','Z','Radius']]);dia[t['ID']]=float(t['OD'])
exec(Path('../.working-seated/harness.py').read_text().split('def add(')[0])
def interp(p):
 d=np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1).cumsum()]
 return np.array([np.interp(np.arange(0,d[-1],.1),d,u) for u in p.T]).T
for j,(n,r,p) in enumerate(tails):
 assert np.linalg.norm(np.array(p[-1])-c[codes[j]][0][:3])<1e-7
 r=rads[j]
 pts=bendSamples(p,r);t=cKDTree(pts)
 for k in c:
  q=np.array(c[k])
  if k==codes[j] or q[:,2].min()>-526 or q[:,1].max()<318 or q[:,0].min()>-200:continue
  w=interp(rounded(q[:,:3],q[1:-1,3].tolist())[1]);dist=t.query(w)[0];g=dist.min()-dia[k]*.5-r
  if g<.2:print(n,k,round(g,3),w[dist.argmin()])
print('5/5 bay handoffs match tab 68.')
