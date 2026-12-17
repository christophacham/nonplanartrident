from pathlib import Path
src=Path('../detail.py').read_text()
src=src[:src.index('def get_shell')] + '''from tracks import field
from scipy.ndimage import map_coordinates
def apply_paths(tag,k,X,T,pow):
 # regularized local stiffness from 32 samples in each tetrahedron
 d=field(tag,k)
 coords=X[T]
 points=np.random.default_rng(816).dirichlet(np.ones(4),size=8)
 points=np.concatenate([np.roll(points,i,axis=1) for i in range(4)])
 def chunk(c):
  r=points@c
  a=map_coordinates(d,(((r.reshape(-1,3)-[-127,-33,-31])*5.-.5).T[::-1]),order=1,mode='nearest',output=np.float32)/255.
  return a.reshape(-1,len(points)).mean(axis=1)
 rho=np.concatenate([chunk(p) for p in np.array_split(coords,10)])
 return rho,np.clip(rho.astype(float)**pow,0.001,1.)[:,None]
def run(tag,k,size,pow):
 p=tag.split('_')[0]+str(k)
''' +src[src.index(' t0=time.time()'):]
src=src.replace("skin=get_shell(X,T,A,p[0] in 'st')","rho,E=apply_paths(tag,k,X,T,pow)").replace(" E=np.where(skin,1.,core)[:,None]","").replace("'skin fraction',np.average(skin,weights=v)","'integrated mass',round(v@rho*.00105,2)")
src=src.replace(' values=[]', ''' values=[]; stress=[]; energies=[]
 cent=X[T].mean(axis=1)
 from skfem.helpers import sym_grad
 def quantile(yy,weight,q):
  idx=yy.argsort()
  cum=np.cumsum(weight[idx])
  return yy[idx][np.searchsorted(cum,cum[-1]*q)]
''')
src=src.replace('  values.append(float(f@u))', '''  values.append(float(f@u))
  full=np.zeros(len(x)*3);full[free]=u
  eps=sym_grad(U.interpolate(full))[:,:,:,0]
  sig=2*float(mu[0]/E[0,0])*eps if False else (2*mu[:,0])*eps+np.eye(3)[:,:,None]*(lam[:,0]*np.einsum('iik->k',eps))
  hydro=np.einsum('iik->k',sig)/3
  vm=np.sqrt(1.5*np.sum((sig-np.eye(3)[:,:,None]*hydro)**2,axis=(0,1)))
  en=np.einsum('ijk,ijk->k',sig,eps)*v
  assert abs(en.sum()/(f@u)-1)<.001
  energies.append(en)
  stress.append(quantile(vm,v*rho,.995))
''')
src=src.replace("f=load(pos,tag)","f=load(pos,kind)").replace("for pos,tag","for pos,kind").replace("print(p,pos,tag,","print(p,pos,kind,")
src=src[:src.index(" print('stats'")]+''' print('stats',tag+str(k),size,pow,*np.round(values,6),*np.round(stress,8),flush=True)
 np.savez('energy'+tag+str(k)+'_'+str(size)+'_'+str(pow)+'.npz',scores=values,stress=stress,rho=rho,center=cent,v=v,en=energies)
if __name__=='__main__':
 for raw in sys.argv[3:]:
  tag=raw.split(':')[0]
  for k in ([int(raw.split(':')[1])] if ':' in raw else [0,2]):
   run(tag,k,float(sys.argv[1]),float(sys.argv[2]))
'''
Path('studyload.py').write_text(src)
