import numpy as np,pickle,trimesh as tm, json,fcl,sys
def load(file):return {j:m for j,n,c,b,m in pickle.load(open(file,'rb'))}
def solid(m):
 g=fcl.BVHModel();g.beginModel(len(m.vertices),len(m.faces));g.addSubModel(m.vertices,m.faces);g.endModel();return fcl.CollisionObject(g)
bodies=load('../../../20.pkl')
O=np.array([-195,155.8,-340])
moving={i:solid(m) for i,m in bodies.items() if i<16}
moving['bed']=solid(tm.util.concatenate([m for j,m in bodies.items() if j<10]))
obj={i:solid(m) for i,m in bodies.items() if i>=16}
request=fcl.DistanceRequest()
def dist(u,v):return fcl.distance(u,v,request,fcl.DistanceResult())
result=[]
for who,k,rotation,x,y,lifts,t in json.load(open('poses.json')):
 R=np.array(rotation)
 mins=np.ones(3)*1.e6
 if k%4 and k not in [381,327,328,731,641]:continue
 for station,offset in enumerate([16,47,78]):
  tr=fcl.Transform(R,O-R@O+[x,y,-lifts[station]])
  for key in ['bed',11+2*station]:moving[key].setTransform(tr)
  for i in [0,4,5,7]:
   holder=obj[offset+i]
   mins[0]=min(mins[0],dist(moving[11+2*station],holder))
   mins[1]=min(mins[1],dist(moving['bed'],holder))
  mins[2]=min(mins[2],*[dist(moving[11+2*station],obj[offset+i]) for i in [1,2]])
 result.append([who,k,*mins])
 if k in (0,30,328,381,731):print(who,k,np.round(mins,4),flush=True)
for shape in ['tube','bloom']:
 a=np.array([v[1:] for v in result if v[0]==shape]);print(shape,'min',a[:,1:].min(0),'turns',a[a[:,1:].argmin(0),0])
