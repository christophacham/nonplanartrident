from examine import *
import scipy.ndimage as nd
from scipy.spatial import cKDTree
from route import *
from frame import fixed
def channel(name, ports,cut=.38):
 g=read('P'+name)
 m=mesh(g)
 # manifold surface plus end plugs. Check whether spaces inside body connect to each other and exterior.
 a,b=m.bounds.copy()
 a-=4;b+=4
 axis=[np.arange(u,v,cut) for u,v in zip(a,b)]
 x,y,z=axis
 xy=np.stack(np.meshgrid(x,y,indexing='ij'),axis=-1).reshape(-1,2)
 hits=[]
 v=np.zeros([len(i) for i in axis],dtype=np.uint8)
 for group in np.array_split(xy,50):
  p=np.column_stack([group,np.full(len(group),a[2])])
  xyz,ix,fi=m.ray.intersects_location(p,np.tile([0,0,1],(len(p),1)))
  i,j,k=np.rint((xyz-a)/cut).astype(int).T
  np.add.at(v,(i,j,k),1)
 occ=(np.cumsum(v,axis=2)%2)>0
 # cap actual port planes
 X,Y,Z=np.ogrid[:len(x),:len(y),:len(z)]
 X=x[X];Y=y[Y];Z=z[Z]
 seeds=[]
 for center,ax,rad,inside in ports:
  delta=[w-o for w,o in zip([X,Y,Z],center)]
  occ|=(abs(delta[ax])<.65)&(sum(d*d for j,d in enumerate(delta) if j!=ax)<rad*rad)
  seeds.append(tuple(np.rint((np.array(inside)-a)/cut).astype(int)))
 cp,ns=nd.label(~occ)
 labels=[int(cp[p]) for p in seeds]
 print(name,'exterior',cp[0,0,0],'port labels',labels,flush=True)
 if 1 in labels:
  dist,ns=nd.label(nd.binary_erosion(~occ))
  print('eroded void',dist[2,2,2],[dist[p] for p in seeds])
if __name__=='__main__':
 channel('Low fork with rear tab support',[((-34,26,166),0,11.2,(-29,26,166)),((30.8,18.7,101.75),2,7.4,(30.8,18.7,105)),((-30.8,18.7,101.75),2,7.4,(-30.8,18.7,105))])
 channel('Right - swept riser',[((30.8,18.7,106),2,9.3,(30.8,18.7,103)),((29.86,-9.75,44.65),0,7.35,(35.5,-9.75,44.65))],.25)
 channel('Right - hollow fan cassette',[((29.28,-9.75,44.65),0,6.8,(24,-9.75,44.65)),((24.5,-8.4,24.9),2,15.5,(24,-9.75,30))],.25)
