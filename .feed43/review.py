from flex import *
import pickle, trimesh as tm,sys
origdata=pickle.load(open('../.working-wire-motion/newhead.pkl','rb'))
def pipe(p,r=2.05,nt=12):
 d=np.gradient(p,axis=0);d/=norm(d,axis=1)[:,None]
 u=np.zeros_like(p);u[0]=[1.,0.,0.]
 for j in range(1,len(u)):
  u[j]=u[j-1]-d[j]*(d[j]@u[j-1]);u[j]/=norm(u[j])
 v=np.cross(d,u)
 a=np.arange(nt)*np.pi*2/nt
 pts=p[:,None,:]+r*(np.cos(a)[None,:,None]*u[:,None,:]+np.sin(a)[None,:,None]*v[:,None,:])
 i=np.arange(nt*(len(p)-1));j=np.where((i+1)%nt==0,i+1-nt,i+1)
 f=np.vstack([np.stack([i,j,j+nt],1),np.stack([j+nt,i+nt,i],1)])
 return tm.Trimesh(pts.reshape(-1,3),f,process=False)
def head():
 a=tm.collision.CollisionManager()
 for n,(v,f) in origdata.items():
  if v[:,2].max()<103 or n in ['31_57'] or n.startswith('rail'):continue
  a.add_object(n,tm.Trimesh(v+O,f,process=False))
 return a
def evals(k,q,hl,debug=False):
 xy,h,c=state(k);p=W@q
 r=pipe(p[::5]-[*xy,0])
 gap,name=hl.min_distance_single(r,return_name=True)
 if debug:print(k,'head',np.round(gap,3),name)
 return gap
def score(s):
 return np.min([s[1]-25,s[4]-1.2,s[5]-1.2,(.55-abs(s[0]-465))*3,-22.35-s[2]])
def choose(k):
 a=[]
 for t in Path('t').glob(str(k)+'_465_*.npz'):
  v=np.load(t);q=v['q'];s=v['s'];a.append((score(s),str(t),q,s))
 return max(a)
if __name__=='__main__':
 H=head();bad=[]
 for k in range(-1,121):
  a,n,q,s=choose(k)
  g=evals(k,q,H,k==-1)
  if a<0 or g<.65:print(k,n,s.round(2).tolist(),round(g,3));bad.append(k)
 print('bad',len(bad));np.save('bad.npy',bad)
