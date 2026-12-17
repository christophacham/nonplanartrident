from setup import *
from scene import nearest
import shapely as sh
import functools
@functools.lru_cache(None)
def line(h):
 # X = across web, d = distance down from print face
 r=min(3.,h-8.05)
 t=np.linspace(0,np.pi/2,13)
 a=np.array([*[(1.85+3.55*np.sin(v),7.85-3.55*np.cos(v)) for v in t],*[(5.4-r+r*np.cos(v),h-r+r*np.sin(v))for v in t]])
 return np.vstack([a,a[::-1]*[-1,1],a[0]])
def xyz(i,p):
 return np.c_[C[i][None,:]+p[:,0,None]*U[i]+p[:,1,None]*V[i],-500-p[:,2]]
def find():
 ids=list(R)
 points=[detailed(R[k],.52) for k in ids];ps=np.vstack(points)
 ii=np.repeat(np.arange(len(ids)),[len(p)for p in points])
 width=np.array([R[k]['diameter']*.5 for k in ids])[ii]
 lengths=np.concatenate([np.cumsum(np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1)]) for p in points])
 tree=cKDTree(ps)
 candidates=[]
 H=np.load('h.npy')
 for i,c in enumerate(C):
  idx=tree.query_ball_point([*c,-516],22)
  if not len(idx):continue
  diff=ps[idx,:2]-c
  x=diff@U[i];y=diff@V[i];d=-500-ps[idx,2];w=width[idx];jj=ii[idx]
  targets={}
  for j in np.unique(jj[(abs(x)<4.8)&(abs(y)<.34)&(d<23)]):
   mask=np.where((jj==j)&(abs(x)<5.3))[0]
   a=mask[np.argmin(abs(y[mask]))]
   if min(y[mask])>=0 or max(y[mask])<=0:continue
   targets[ids[j]]=[round(lengths[idx[a]],1),d[a]+w[a]+.64]
  if not targets:continue
  # circle clearance envelope on wire center against nearest part of strap and lock
  heights=sorted(set(max(10.65,round(v[1]+step,1)) for v in targets.values() for step in [.05,.35,.75,1.25]))
  Z=H[round(-c[0]),round(c[1])]
  for h in heights:
   if h+2>8+Z:continue
   used={k:float(v[0]) for k,v in targets.items()if h>=v[1]-.09}
   if not used:continue
   if any(h-(targets[k][1])>5.6 for k in used) and min(h-targets[k][1] for k in used)>1.5:continue
   if any(c0['i']==i and set(c0['w'])==set(used) for c0 in candidates[-5:]):continue
   a=line(h);s=a[:,0];z0=a[:,1]
   b=(abs(x)<9)&(abs(y)<5.6)&(d<h+6)
   distances=np.sqrt((np.maximum(np.sqrt((s[:,None]-x[b])**2+(z0[:,None]-d[b])**2)-.495,0))**2+(np.maximum(abs(y[b])-1.42,0))**2)-w[b]
   if distances.min(initial=99)<.095:continue
   hd=np.sqrt(np.maximum(abs(x)-2.05,0)**2+np.maximum(abs(y)-2,0)**2+np.maximum(abs(d-h-1.25)-1.1,0)**2)-w
   if hd.min(initial=99)<.1:continue
   top=xyz(i,np.array([[u,v,h+2.46] for u in [-2,0,2] for v in [-2,0,2]]))
   if any(nearest(pt)[0]<.16 for pt in top):continue
   candidates.append(dict(i=i,h=h,w=used))
 return candidates
if __name__=='__main__':
 init(sys.argv[1])
 can=find()
 Path('c'+sys.argv[1]+'.json').write_text(json.dumps(can))
 for k,o in R.items():
  if k.startswith(('H','M')):continue
  print(k,int(o['length']), ' '.join('%d@%d'%(c['i'],c['w'][k]) for c in can if k in c['w']))
