exec(open('routetest.py').read().split('def calc')[0])
x=np.repeat(np.arange(11),11)*25-125;z=39.2-(np.tile(np.arange(11),11)*25-125)
end=np.column_stack([x,x*0+241.071,z])
def route(c1,c2,dz):
 start=end*0+[-1.75,245.22,-206]
 up=end*0+[-1.75,308,dz]
 p=bez(start,start+[0,0,c1],up+[0,-c2,0],up)[0]
 print('route',c1,c2,dz,'edge',p[np.argmin(abs(p[:,1]-280))].round(2),'L',np.linalg.norm(np.diff(p,axis=0),axis=1).sum().round(1))
 for k in range(2):
  mask=(d[k,:121,:-1]*.5+d[k,:121,1:]*.5)
  data=np.concatenate([d[k,:121],mask],axis=1)
  dist=np.linalg.norm(p[:,None,None]-data,axis=-1).min(axis=(0,2))
  print(k,dist.min().round(2),np.sum(dist<[12,5][k]),dist[60].round(2),np.where(dist<[12,5][k])[0][:15])
for a in [(24,51,-153),(22,60,-158),(24,65,-155),(31,60,-160),(30,62,-158),(22,65,-156),(20,66,-158),(24,63,-160),(33,65,-163),(33,73,-162)]:
 route(*a)
