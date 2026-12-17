from analysis import *
import json
def case(name,t=None,show=True):
 path=Path(name)
 a=np.load(path/'mesh.npz'); f=a['fluid']; cells=np.argwhere(f); x,y,z=map(mid,[a['x'],a['y'],a['z']])
 vx=x[cells[:,0]];vy=y[cells[:,1]];vz=z[cells[:,2]]
 if t is None:t=max(int(k.name) for k in path.glob('[1-9]*') if (k/'phi').exists())
 w=path/str(t)
 U=read((w/'U').read_bytes());p=read((w/'p').read_bytes())*1.2
 phi=(w/'phi').read_bytes();q=read(phi);ex=read(phi,b'outlet').sum()*60000
 ob=np.load(path/'index.npz')
 A,B=ob['left'],ob['right'];k=a['k0']
 cross=(cells[A,2]==k-1)&(cells[B,2]==k)
 L=-q[cross&(vx[A]<0)].sum()*60000;R=-q[cross&(vx[A]>0)].sum()*60000
 uv=np.zeros(f.shape+(3,),np.float32)
 uv[f]=U
 ui=RGI((x,y,z),uv,bounds_error=False,fill_value=0)
 r=np.sqrt(np.linspace(4,16,81));theta=np.linspace(-np.pi/8,np.pi/8*15,480,endpoint=False)+np.pi/480
 ax=r[:,None]*np.cos(theta);ay=r[:,None]*np.sin(theta)
 l=np.linalg.norm(ui((ax,ay,np.full_like(ax,-.29))),axis=2).reshape(len(r),8,-1).mean((0,2))
 # flux-weighted total pressure in the 15 mm inlet extension, at 55 mm from elbow axis
 u=.71933980034;v=.69465837046
 S=-vx*u+(vy-18)*v
 up=p+.6*(U**2).sum(1)
 p0=(vz[A]>120)&(S[A]>=55)&(S[B]<55);p1=(vz[B]>120)&(S[B]>=55)&(S[A]<55)
 def tot(j,sg):
  return ((up[A[j]]+up[B[j]])*.5*q[j]*sg).sum(),(q[j]*sg).sum()
 pt,fl=np.sum([tot(p0,1),tot(p1,-1)],axis=0)
 dp=pt/fl
 if show: print(name,t,'net',round(ex,2),'fork',round(fl*6e4,2),'LR',round(L,2),round(R,2),'inlet Pt',round(dp,1),'ring',round(l.mean(),2),'max',np.linalg.norm(U,axis=1).max().round(2),'sectors',np.round(l,2))
 return dict(name=name,t=t,Q=float(a['rate']),net=ex,fork=fl*6e4,L=L,R=R,dp=dp,ring=l.mean(),sectors=l.tolist()),ui
if __name__=='__main__':
 for name in sys.argv[1:]:
  for t in sorted(int(k.name) for k in Path(name).glob('[1-9]*') if (k/'phi').exists()):case(name,t)
