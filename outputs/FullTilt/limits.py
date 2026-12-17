from load_cases import *
a,d=np.meshgrid(np.arange(0,30.1,.25),np.arange(0,360,.5),indexing='ij')
r,b,s=grid(a.ravel(),d.ravel());p=b[:,0]+r@np.array([120.,85.,0.])
z=156.751477
for w in (254,250):
 xy=w/2*np.abs(r[:,:2,:2]).sum(-1)
 spans=[p[:,:2]+v*r[:,:2,2] for v in (45.7,245.7)]
 lo=np.minimum(*spans)-xy;hi=np.maximum(*spans)+xy
 print('Horizontal extent',w,lo.min(0),hi.max(0),hi.max(0)-lo.min(0))
 for side in [0,w/2]:
  low=(z-245.7*r[:,2,2]+b[:,:,2].T-side*abs(r[:,2,:2]).sum(1)).min(1)
  high=(z-45.7*r[:,2,2]+b[:,:,2].T+side*abs(r[:,2,:2]).sum(1)).max(1)
  print('half-width',side,'min',low,'max',high,'stroke',high-low)
for name in ['18 payload','36 payload','18 total','36 total']:
 w,m,bed=cases[name]
 h=200.
 staticload=static(a,d,h,m,bed)
 p=staticload+pull(s.reshape(staticload.shape))
 print(name,'min contact',p.min(),'peak',staticload.max())
 for i in [0,1,2]:
  j=np.unravel_index(np.argmax(staticload[...,i]),a.shape)
  print(LABELS[i],a[j],d[j],staticload[j])
