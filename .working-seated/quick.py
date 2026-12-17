from cross import *
def tube(o):
 pts=o['points'];a=[]
 for e in o['segments']:
  a.append(e[0])
  if len(e)==3:
   # subdivide the arcs from the analytic profile via points
   st=np.argmin(np.linalg.norm(pts-e[0],axis=1));end=np.argmin(np.linalg.norm(pts-e[-1],axis=1))
   a.extend(pts[st+1:end])
 a.append(pts[-1]);p=np.array(a)
 n=np.linspace(0,2*pi,27,endpoint=False)
 u=[]
 for i in range(len(p)):
  v=unit(p[min(i+1,len(p)-1)]-p[max(i-1,0)])
  if i==0:t=unit(np.cross(v,[1,0,0] if abs(v[0])<.75 else [0,1,0]))
  t=unit(t-(t@v)*v)
  u.append(p[i]+(np.cos(n)[:,None]*t+np.sin(n)[:,None]*np.cross(v,t))*o['diameter']*.5)
 N=len(n);m=np.arange((len(p)-1)*N);j=np.where((m+1)%N,m+1,m+1-N)
 f=np.vstack([np.c_[m,j,m+N],np.c_[j,j+N,m+N]])
 return tr.Trimesh(np.vstack(u),f,process=False)
def cmq():
 c=tr.collision.CollisionManager()
 for k,o in R.items():c.add_object(k,tube(o))
 return c
if __name__=='__main__':
 init(sys.argv[1]);cm=cmq()
 print('check',cm.in_collision_internal(return_names=True),flush=True)
 load()
 for (k,s,c,g),_ in special():
  a=fast(s);key=k.split()[0];print(key,cm.in_collision_single(a,return_names=True)[1],check(a),flush=True)
 for i,q in select('c'+sys.argv[1]+'.json').items():
  if i in [3,4,6,9,10,12,16,18,228,230,231,225,239,237,363,109,274,423]:continue
  for diff in [0,.45,1.05]:
   a=fast(drawn(i,q['h']+diff))
   hit,n=cm.in_collision_single(a,return_names=True)
   if not hit and not check(a):
    print(i,round(q['h']+diff,2),' '.join(q['w']),flush=True);break
  else:print('omit',i,sorted(n),flush=True)
