from finalcheck import *
points=np.loadtxt('direct.csv',delimiter=',')
old=np.loadtxt('poses.csv',delimiter=',',skiprows=1)
print('shape',points.shape,'worst differences',np.abs(old-points[:,[0,*range(2,13)]]).max(0))
assert points[-1,1]==1 and points.shape[0]==11717
errors={}
for i,row in enumerate(points):
 tn,pk,t,d,z,x,y=row[:7]
 place(tool,o=np.array([x-195.,y+153.251,-204.809]))
 for name,a,b in shapes(t,d,z,x,y):
  if test(a,b):errors.setdefault(name,[]).append(i)
 if i%3000==0:print(i,list(errors))
print('Completed',len(points),'errors',[(k,len(v),v[:3]) for k,v in errors.items()])
