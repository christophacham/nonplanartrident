from close import *
for j in range(4):
 t=tr.load('../w'+str(j)+'.stl');x,y,z=t.vertices.T
 for a in (-32,-25,-20,-15,-10,-5,-1,2,5,8,10,14,20):
  v=(abs(y-a)<0.6)&(x<-95)
  if v.any():print('wire',j,'y',a,np.round([x[v].min(),x[v].max(),z[v].min(),z[v].max()],2))
b=loadb('closed')
for x in [78,110,120,134]:profile(b,x)
