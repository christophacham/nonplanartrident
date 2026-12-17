from headscan import *
origin=np.array([-195.004,153.251,-204.809])
obs['motor']=tr.load('../.working-dd15/hot18/stock55.stl')
for i,n,c,b,m in pickle.load(open('../.working-dd15/hw/10.pkl','rb')):
 if b[0]<-130 and b[3]>-260 and b[2]<-35 and b[5]>-200 and b[4]>120 and b[1]<250:
  obs['rail'+str(i)]=m.copy().apply_translation(-origin)
  if m.extents[0]>100:print(n,m.bounds)
with open('newhead.pkl','wb') as f:pickle.dump({k:(np.array(v.vertices),np.array(v.faces)) for k,v in obs.items()},f)
print('cached')
a=tr.util.concatenate(list(obs.values()))
def vox():
 import scipy.ndimage as nd
 pmin=np.array([-46,-36,7]);pmax=np.array([46,79,164]);s=.55
 grid=np.zeros(np.ceil((pmax-pmin)/s).astype(int),bool)
 for ax in [0,1,2]:
  ii=[k for k in range(3)if k!=ax]
  pp=np.indices(grid.shape[ii[0]:ii[0]+1]+grid.shape[ii[1]:ii[1]+1]).reshape(2,-1).T
  ps=np.zeros([len(pp),3]);ps[:,ii]=pp*s+pmin[ii];ps[:,ax]=pmin[ax]-100
  dirs=np.zeros_like(ps);dirs[:,ax]=1
  v=a.ray.intersects_location(ps,dirs,multiple_hits=True)[0]
  c=np.rint((v-pmin)/s).astype(int);c=c[((c>=0)&(c<grid.shape)).all(axis=1)]
  grid[tuple(c.T)]=True
  print('grid',ax,grid.sum())
 d=nd.distance_transform_edt(~grid)*s;np.savez('sdf.npz',pmin=pmin,s=s,d=d.astype(np.float32));print('done')
vox()
