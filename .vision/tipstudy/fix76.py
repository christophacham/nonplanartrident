from emit76 import *
def unit(x):return x/np.linalg.norm(x)
def curved(pts,rad,fillet=.55):
 pts=np.array(pts)
 edges=[];p=pts[0]
 for a,b,c in zip(pts,pts[1:],pts[2:]):
  u=unit(a-b);v=unit(c-b);f=math.tan(.5*math.acos(np.clip(-u@v,-1,1)))
  if f<.001:continue
  t=min(fillet*f,np.linalg.norm(a-b)*.45,np.linalg.norm(c-b)*.45)
  r=t/f;w=unit(u+v);m=b+w*(math.hypot(t,r)-r)
  q=b+u*t
  edges.append(cq.Edge.makeLine(tuple(p),tuple(q)))
  p=b+v*t
  edges.append(cq.Edge.makeThreePointArc(tuple(q),tuple(m),tuple(p)))
 edges.append(cq.Edge.makeLine(tuple(p),tuple(pts[-1])))
 d=unit(pts[1]-pts[0])
 return cq.Workplane(plane(pts[0],np.cross(d,[.3,.34,.51]),d)).circle(rad).sweep(cq.Wire.assembleEdges(edges),isFrenet=True).val()
def fix():
 rec=pickle.load(open('v76/device.pkl','rb'));a=cq.Assembly(name='76 EZON camera')
 l=P-.51*U
 for i,(k,g,c)in enumerate(parts76()):
  if k=='Flex core 4':
   g=curved([l+D*9.12,l+D*11.49,[0,-25.66,17.78],[.74,-25.4,19.60],[1.73,-24.91,19.95],[3.11,-24.7,19.98],[5.02,-24.7,19.98]],.131,.86)
   rec[i]=(k,*tess(g),c)
  add(a,k,g.translate(tuple(datum)),c)
 pickle.dump(rec,open('v76/kit.pkl','wb'))
 path=out/'76 EZON camera.step';a.export(str(path));print('done',flush=True)
def check():
 rec=pickle.load(open('v76/kit.pkl','rb'))
 b=pickle.load(open('v76/C.pkl','rb'))[0];c=tm.collision.CollisionManager();c.add_object('plate',b)
 for k,v,f,col in rec:
  m=tm.Trimesh(v,f)
  hit,pairs=c.in_collision_single(m,return_names=True)
  if hit:print('check',k,pairs)
  c.add_object(k,m)
if __name__=='__main__':fix();check()
