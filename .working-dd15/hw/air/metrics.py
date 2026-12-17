from results import *
def info(d,step=None):
 p=np.load(d/'mesh.npz')['p']*1e3
 if step==None:step=max(int(t.name) for t in d.iterdir() if t.name.isdigit() and (t/'phi').exists())
 b=d/str(step)
 phi=field(b/'phi','outlet')
 U=field(b/'U','outlet').reshape(-1,3)
 vel=field(b/'U').reshape([i-1 for i in p.shape[:3]]+[3])
 direction=np.einsum('i,ij->j',phi,U)/phi.sum()
 a=np.degrees(np.arctan2(direction[1:],direction[0]))
 return p,vel,direction,a
if __name__=='__main__':
 for d in sorted(Path('base').glob('??')):
  try:p,vel,v,ang=info(d)
  except Exception as e:print(e);continue
  print(d, np.round(v,2),np.round(ang,1),'max',np.max(np.linalg.norm(vel,axis=-1)).round(1))
