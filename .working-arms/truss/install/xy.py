from limits import *
from scipy.spatial import ConvexHull
# Vertical clearance to an infinite plane. Conservative at the edges of the physical plate.
normal=R[:,:,2]; n=normal/normal[:,2,None]
top=(B*n).sum(axis=1)+max(v[:,2].max()for v,f in lift[:16])/normal[:,2]
verts=combined([bone(i) for i in range(len(mp)) if classify(i)=='head' and i!=646])[0]
verts=verts[ConvexHull(verts).vertices]
print('tip',np.round(verts[verts[:,2]<-205.4].mean(axis=0),3),len(verts))
y0=153.251;x0=-195.004
path=np.linspace(-125,125,11)
xs=path+x0;ys=path+155.8
h=np.concatenate([(verts@nn.T).min(axis=0) for nn in np.array_split(n,60)])-top
# The X bridge translates only in Y. Carriage and shuttle translate on both axes.
xitems=[i for i,(j,r,chain,b) in scene.items()if i>735 and len(chain)>3 and chain[3]=='X Axis:1 <1>']
fixedx=[i for i in xitems if bboxgap(bounds(fixed[i][0]),np.array([-222.,180,-185,-168.,200.,-140]))<.1 and bounds(fixed[i][0])[3]-bounds(fixed[i][0])[0]<100]
print('slide',len(fixedx))
def bottom(items,slide=False):
 # Support along the plate normal. Exclude points that are permanently beyond the plate's complete XY envelope.
 V=combined([fixed[i]for i in items])[0]; V=V[ConvexHull(V).vertices]
 return np.concatenate([(V@nn.T).min(axis=0) for nn in np.array_split(n,100)])-top
head=np.minimum(h,bottom(fixedx))
rail=bottom([i for i in xitems if i not in fixedx])
# Conservative axis-aligned bed bound for moving hardware, break into thin strips for rail, belts and side joints.
worldhigh=max(v[:,2].max() for v,f in lift[:16])
print('min',h.min(),rail.min())
guard=rail.copy()
D=n[:,0,None]*path[None,:]
E=n[:,1,None]*(ys[None,:]-y0)
caps=np.minimum(head[:,None,None]+D[:,:,None]+E[:,None,:],guard[:,None,None]+E[:,None,:])
def calc(tilt,dir):
 ix=np.where((ang[:,0]==tilt)&(ang[:,1]==dir))[0][0]
 print(ang[ix], 'head center',h[ix], 'XY head bound',head[ix]+D[ix].min()+E[ix].min(), 'XY beam bound',rail[ix]+E[ix].min(),'parked beam',rail[ix], 'range',np.min(caps[ix]),np.max(caps[ix]))
for t,d in [(15,330),(0,0),(30,0),(30,330),(30,180),(30,270),(30,90),(30,30)]:calc(t,d)
np.savez('xy.npz',head=head,rail=rail,raw=h,D=D,E=E)
