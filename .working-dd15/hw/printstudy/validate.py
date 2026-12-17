from design import *
import json
wire=tm.load_scene(os.path.join(os.environ['ROOT'],'outputs/DownDraft20/DD20 - 15 installed heads.glb'))
items=[]
for name in wire.graph.nodes_geometry:
 if not name.startswith('01 '):continue
 key=wire.graph[name][1]
 if key.startswith('guide'):continue
 g=wire.geometry[key].copy()
 g.vertices=1000*np.column_stack([g.vertices[:,0],-g.vertices[:,2],g.vertices[:,1]])
 if g.bounds[0,2]<45:items.append(g)
head=tm.util.concatenate(items)
tool=bvh(head)
print('Bambu',head.bounds,flush=True)
centers=setup()
def printat(t,d):
 R,o,dz,sl=pose(t,d)
 w=R@(C+[0,0,plateH])+o
 rise=(-204.809-.64)-w[2]
 x,y=w[:2]-[-195,153.251]
 place(tool,o=np.array([w[0],w[1],-204.809]))
 h=hits(t,d,rise,(x,y))
 if test(bed,tool):h.append('tool')
 return h
if __name__=='__main__':
 for z in [.3,25,50,80]:
  plateH=45.7+z
  f=[]
  for d in range(0,360,5):
   for t in range(1,32):
    h=printat(t,d)
    if h:
     f.append([t,d,h])
     break
   else:f.append([32,d,['above']])
  print(z,'first',min(f),'last',max(f),'directions',f[::18],flush=True)
 err={}
 minimum={}
 maxRadius=0
 poses=[]
 for i in range(641*12+1):
  s=max(0,(i/12-1)*.3)
  local,w,t,d,up,x,y,dz,sl=rim(s,i*pi/6,centers)
  if i%12==0 and i<12:print('start',w,t,d,up,x,y,flush=True)
  poseinfo=(round(i/12,3),round(t,1),round(d,1))
  place(tool,o=np.array([w[0],w[1],-204.809]))
  for name,a,b in pairs(t,d,up,(x,y)):
   if test(a,b):err.setdefault(name,[]).append(poseinfo)
   elif i%96==0 and name in ('bed-beam','bed-gantry','bed-sideduct','bed-frame','bed-carriage','plate0','plate1','plate2','post0','post1','post2'):
    minimum[name]=min(minimum.get(name,(1e4,)),(distance(a,b),poseinfo))
  if test(bed,tool):err.setdefault('bed-tool',[]).append(poseinfo)
  poses.append([s,t,d,up,x,y,*(dz+up),*sl])
 print('bounds',np.min(poses,axis=0).round(3),np.max(poses,axis=0).round(3),flush=True)
 print('first 4 hits',[(k,len(v),v[:4]) for k,v in err.items()],flush=True)
 print('minimum',minimum,flush=True)
