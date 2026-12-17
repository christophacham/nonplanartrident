from analysis import *
for xx in ['B1','H1','B0','H0']:
 n=Path(xx)
 for c in sorted(n.glob('[1-9]*'),key=lambda f:int(f.name)):
  if (c/'phi').exists() and (c/'p').exists():
   d=np.load(n/'mesh.npz');u=np.zeros((*d['fluid'].shape,3)); u[d['fluid']]=read((c/'U').read_bytes());f=RGI([mid(d[k]) for k in 'xyz'],u);t=np.arange(8)[:,None]*np.pi/4;r=np.linspace(1,3,101)[None];v=np.linalg.norm(f((r*np.cos(t),r*np.sin(t),-.54 if xx[0]=='B' else .1)),axis=-1).mean(1)
   fi=read((c/'phi').read_bytes(),b'inlet').sum()
   print(c,round(v.mean(),2),v.round(2),'flow', round(-fi*60000,2))
