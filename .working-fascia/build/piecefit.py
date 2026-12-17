from livefinal import read
from exactplate import *
a=dict(read('concealed base'))
for name,n in [('Left honeycomb - concealed mounts','Fit coupon - left grille'),('Left side mesh - 0.8 mm','Fit coupon - mesh')]:
 m=a[name];q=m.slice_plane([0,107,0],[0,1,0],cap=True).slice_plane([0,142,0],[0,-1,0],cap=True)
 R=tr.transformations.euler_matrix(0,np.pi/2,np.pi/2)
 save(q.apply_transform(R),n)
