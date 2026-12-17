from solve76 import *
from scipy.spatial.distance import cdist
from scipy.interpolate import CubicSpline
P0=np.array([6.50,-24.32,20])
local=[P0,[10.44,-24.32,20.0],[10.44,-15.75,20.55],[10.35,-11.3,25.1],[11.7,-9.4,26.9],[12.05,8.8,45.6],[12.05,8.8,58.9],[6.3,14.6,65.2],[6.3,18.9,69.5],[6.3,18.9,77.9],[6.3,23.1,82.1],[17.9,34.8,93.8],[17.9,34.8,97.0],[21.1,38.,105.5],[21.1,38.5,114],[21.1,44.8,120.3],[16.3,50.2,125.6],[11.6,54.9,134.1],[4.67,59.69,141.5]]
# route manually guided round links
more=[[-190,222,-45],[-197,227,-41],[-213,232,-48],[-232,228,-61],[-268,222.85,-63],[-349.27,222.85,-63],[-349.27,347,-63],[-278,347,-63],[-278,347,-7],[-278,430,-7]]
def line(p,r):
 return p+(np.arange(0,np.linalg.norm(r-p),.32)/np.linalg.norm(r-p))[:,None]*(r-p)
def fil(pts,rad=None):
 seq=[];pts=np.array(pts);rads=[0];t=pts[0]
 for j,(a,b,c)in enumerate(zip(pts,pts[1:],pts[2:]),1):
  u=norm(a-b);v=norm(c-b);th=np.arccos(np.clip(-u@v,-1,1));f=np.tan(th/2)
  da=np.linalg.norm(b-a);dc=np.linalg.norm(c-b)
  h=min((rad[j] if rad is not None else 9)*f,da*(.85 if j==1 else .47),dc*.47)
  if rad is not None:h=rad[j]*f
  r=h/f;rads.append(r)
  q=b+h*u;w=b+h*v;o=b+norm(u+v)*np.hypot(h,r)
  seq.extend(line(t,q))
  x=q-o;y=-u*r
  for ang in np.arange(0,th,.24/r):seq.append(o+x*np.cos(ang)+y*np.sin(ang))
  t=w
 seq.extend(line(t,pts[-1]));seq.append(pts[-1])
 return np.array(seq),np.array(rads+[0])
def routing():
 path=np.vstack([np.array(local)+n.datum,more])
 _,rs=fil(path)
 rs[1]=2.65
 rs[-6:]=[6,60,60,9,15,0]
 return path,rs
def radiuscheck(pts,rad):
 lens=np.linalg.norm(np.diff(pts,axis=0),axis=1);u=norm(np.diff(pts,axis=0));b=np.arccos(np.clip(np.sum(u[1:]*u[:-1],1),-1,1))
 left=np.r_[0,rad[1:-1]*np.tan(b/2),0];gap=lens-left[:-1]-left[1:]
 print('corner',[(i,round(float(l),2))for i,l in enumerate(gap)if l<.1])
def tessg(g):
 v,f=g.tessellate(.12,.33);return tm.Trimesh([a.toTuple()for a in v],f,process=False)
def upper():
 m={}
 for i in range(11):
  k='h'+str(i);m[k]=tessg(gh('../../.work-head-select/cache/'+k+'.brep'))
 for i in (5,7,8):
  k='f'+str(i);m[k]=tessg(gh('../../.work-head-select/cache/'+k+'.brep'))
 for i in range(9):
  m['braid'+str(i)]=tessg(gh('../../.work-braid/'+str(i)+'.brep'))
 v,f=pickle.load(open('../../.feed43/motion/corner/render.pkl','rb'))['fixed'];m['frame']=tm.Trimesh(v[:,:3],f[(v[f,2].max(1)>-105)&(v[f,0].min(1)<-100)],process=False)
 m['Ccam']=tm.util.concatenate([tm.Trimesh(v,f,process=False)for k,v,f,c in pickle.load(open('../imx.pkl','rb'))if k.startswith('C ')])
 return m
def report(v,m,threshold=2.6):
 # nearest sampled points
 u=tm.util.concatenate(list(m.values()));tt=np.repeat(list(m),[len(j.faces)for j in m.values()])
 bounds={k:j.bounds for k,j in m.items()}
 from scipy.spatial import cKDTree
 from trimesh.proximity import closest_point
 for k,g in m.items():
  a,b=g.bounds;mask=((v>=a-threshold)&(v<=b+threshold)).all(1)
  if not mask.any():continue
  q=v[mask]
  _,dist,_=closest_point(g,q)
  i=dist.argmin()
  if dist[i]<threshold:print(k,round(float(dist[i]),2),q[i].round(2),flush=True)
def main():
 path,rs=routing();radiuscheck(path,rs)
 v,_=fil(path,rs)
 print('length',np.linalg.norm(np.diff(v,axis=0),axis=1).sum())
 ob=existing();report(v-n.datum,ob,1.85)
 for k in live:
  if not k['id'].startswith('H'):continue
  d=cdist(v,np.array(k['points'])).min(1)-k['diameter']*.5
  if d.min()<2.4:print(k['id'],d.min(),(v[d.argmin()]-n.datum).round(2))
 if not Path('v76/upper.pkl').exists():pickle.dump(upper(),open('v76/upper.pkl','wb'))
 report(v,{k:g for k,g in pickle.load(open('v76/upper.pkl','rb')).items()if k!="frame"})
if __name__=='__main__':main()
