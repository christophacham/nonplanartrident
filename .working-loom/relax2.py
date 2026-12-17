from scene import *
import layout
layout.make()
def moving(k):return not k.startswith(('H','M','P','FR','FL')) and k not in ('B01','B02')
def relax():
 old={k:o['path'].copy() for k,o in R.items()}
 for step in range(20):
  names=list(R)
  p={k:detailed(R[k],.68) for k in names}
  tree={k:cKDTree(p[k]) for k in names}
  boxes={k:np.array([q.min(0)-R[k]['diameter']/2-.2,q.max(0)+R[k]['diameter']/2+.2])for k,q in p.items()}
  Q={}
  def push(k,i,direction,delta):
   if not moving(k):return
   path=R[k]['path'];pt=p[k][i]
   u=path[1:]-path[:-1]
   t=np.clip(((pt-path[:-1])*u).sum(1)/np.sum(u*u,axis=1),0,1)
   ds=np.linalg.norm(pt-path[:-1]-t[:,None]*u,axis=1)
   j=ds.argmin()
   weights=np.zeros(len(path));weights[j]=1-t[j];weights[j+1]=t[j];weights[0]=weights[-1]=0
   if k.startswith('D0'):
    weights[(path[:,1]<=305)&(path[:,1]>=112)]=0
   if sum(weights)<.08:return
   Q.setdefault(k,[]).append((weights,direction,min(delta,2.9)))
  conflicts=[]
  for i,k in enumerate(names):
   for l in names[i+1:]:
    if not (moving(l) or moving(k)):continue
    if any(boxes[k][0]>boxes[l][1]) or any(boxes[l][0]>boxes[k][1]):continue
    if min(np.linalg.norm(p[k][e]-p[l][f])for e in (0,-1)for f in (0,-1))<.05:continue
    d,idx=tree[l].query(p[k]);a=np.argmin(d);b=idx[a]
    sep=d[a]-(R[k]['diameter']+R[l]['diameter'])/2
    if sep>.35:continue
    n=p[k][a]-p[l][b]
    def tangent(k,a):return unit(p[k][min(a+2,len(p[k])-1)]-p[k][max(a-2,0)])
    v=np.cross(tangent(k,a),tangent(l,b))
    if np.linalg.norm(v)>.15 and a*b and a<len(p[k])-1 and b<len(p[l])-1:
     v=unit(v);n=v if v@n>0 else -v
    else:n=unit(n)
    delta=(.39-sep)*(.61 if moving(k) and moving(l) else 1.06)
    push(k,a,n,delta);push(l,b,-n,delta)
    if sep<.1:conflicts.append((k,l,round(sep,1)))
  for k in names:
   if not moving(k):continue
   worst={}
   for j,pt in enumerate(p[k]):
    if j<4 or j>=len(p[k])-4:continue
    dist,name,w=nearest(pt)
    gap=dist-R[k]['diameter']/2
    if gap<.4 and gap<worst.get(name,(2,))[0]:
     worst[name]=(gap,j,unit(pt-w))
   for name,(gap,j,n) in worst.items():
    push(k,j,n,.45-gap)
    if gap<.1:conflicts.append((k,name[:6],round(gap,1)))
  if step%4==0:print(step,len(conflicts),conflicts[:9],flush=True)
  if not conflicts and step>=6:break
  for k,rows in Q.items():
   mat=np.vstack([np.outer(w,n).ravel() for w,n,_ in rows]);target=np.array([d for _,_,d in rows])
   x=mat.T@np.linalg.solve(mat@mat.T+.015*np.eye(len(rows)),target)
   o=R[k]
   adj=o['path']+.83*np.clip(x.reshape(-1,3),-2.,2.)
   seg,sm,rad=rounded(adj,o['bend'])
   if rad<=o['diameter']*.54:continue
   o.update(path=adj,segments=seg,points=sm,radius=rad,length=np.linalg.norm(np.diff(sm,axis=0),axis=1).sum())
  Path('adjust.json').write_text(json.dumps({k:np.round(o['path'],3).tolist() for k,o in R.items() if np.max(abs(o['path']-old[k]))>.0001}))
 pack();audit('finalcheck.txt')
 print('remaining',pairs(.1),flush=True)
relax()
