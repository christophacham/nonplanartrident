from wire import *
from scipy.spatial import cKDTree
c=np.load('bundled.npz');gaps=[];stations=[];cross=[]
for xy,h,w in zip(a['xy'],a['ctrl'],c['ctrl']):
 x=fine@h;y=W@w
 lx,r1=profile(x);ly,r2=profile(y)
 def clearance(p,s,d):
  q=cdist(p,p)
  q[np.abs(s[:,None]-s[None,:])<2.2*d]=np.inf
  return q.min()-d
 gaps.append([clearance(x,lx,19.),clearance(y,ly,6.),cKDTree(x).query(y)[0].min()-12.5])
 for tag,path,dist,clips,d in [('hose',x,lx,[74.44,166.44,258.42,477.37],11.5),('wire',y,ly,ly[np.rint(np.array([22,37,52,85])*364/88).astype(int)],5.25)]:
  for j,t in enumerate(clips):
   u=np.argmin(abs(dist-t))
   p=path[max(0,u-4):u+5]
   xx,yy,zz=p.T
   wall=np.minimum.reduce([xx+400,10-xx,400-yy,yy+10,-zz-20])
   dx=np.minimum(xx+380,-10-xx);dy=np.minimum(yy-10,380-yy);dz=np.maximum(-zz-40,0)
   g=np.hypot(np.maximum(np.minimum(dx,dy),0),dz)
   post=np.hypot(np.maximum(xx+380,0),np.maximum(380-yy,0))
   val=min(g.min(),post.min(),wall.min())-d
   stations.append(val)
   if val<0:cross.append((xy,j,tag,round(val,2)))
print('separation',np.min(gaps,axis=0),'rail lip clip',np.min(stations),len(cross),cross[:5])
print('minimum',a['stat'].min(0),'maximum',a['stat'].max(0))
print('wire',c['st'].min(0),c['st'].max(0))
print('corner radii',a['stat'][[0,10,110,120],1])
