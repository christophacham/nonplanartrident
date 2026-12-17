from analysis import *
def wall(c):
 p=np.full(c.fluid.shape,np.nan);p[c.fluid]=1.2*read((Path(c.name)/str(c.t)/'p').read_bytes())
 return p[:,:,0]
def hits(c):
 p=wall(c)
 X,Y=np.meshgrid(c.cx/np.cos(c.ang),c.cy,indexing='ij')
 d=np.hypot(X,Y)
 for s in [-1,1]:
  ok=(s*X>0)&(d>0)&(d<22)
  i=np.unravel_index(np.nanargmax(np.where(ok,p,np.nan)),p.shape)
  yield X[i],Y[i],p[i]
def review(c):
 p=wall(c)
 X,Y=np.meshgrid(c.cx/np.cos(c.ang),c.cy,indexing='ij')
 d=np.hypot(X,Y);r=(d>2)&(d<4)
 print(c.name,c.t, 'highest pressure x y Pa',np.round(list(hits(c)),1).ravel(),'max inside 2-4',round(p[r].max(),2),'near layer mean at .20 .55 1.0',np.round([c.ring(h).mean() for h in [.2,.55,1.0]],2))
 for side in [-1,1]:
  x=side*16
  y=np.arange(-25,10,.2);z=np.arange(8,16.8,.2)
  Y,Z=np.meshgrid(y,z)
  u=c.vel(x,Y,Z)
  w=np.maximum(-side*u[:,:,0],0)**2
  w/=w.sum()
  mx=np.unravel_index(w.argmax(),w.shape)
  print('y z centroid',np.round([(Y*w).sum(),(Z*w).sum()],1),'peak',np.round([Y[mx],Z[mx],*u[mx]],1),'angle',round(np.degrees(np.arctan2(-(w*u[:,:,2]).sum(),-side*(w*u[:,:,0]).sum())),1))
if __name__=='__main__':
 for n in sys.argv[1:]:review(Case(n))
