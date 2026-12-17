from pathlib import Path
import numpy as np,json
out=Path('../outputs/R2 250/Daylight B')
out.mkdir(exist_ok=True)
rail={'L':([-390,222,-40],[0,-1,0],[1,0,0]),'R':([0,222,-40],[0,1,0],[-1,0,0]),'F':([-169,0,-40],[1,0,0],[0,1,0])}
configs={}
for k,(c,x,u) in rail.items():
 n=(np.array(u)+[0,0,-1])/np.sqrt(2);R=np.stack([x,np.cross(n,x),n])
 configs[k]=(c-4*np.array(u)+[0,0,-5.5]+2*n,R)
def pos(i,x,y,z):
 c,R=configs[i];return np.round(c+np.array([x,y,z])@R,4)
def routes():
 result={}
 for d,s in [(1,'P'),(-1,'N')]:
  def pad(i,e):
   y=d*1.27-.005*e
   return [pos(i,109.5*e,y,-2),pos(i,109.5*e,y,-5.25),pos(i,139*e,y,-5.25)]
  z=-43.3-d*.95
  result['DL2'+s]=pad('R',-1)+[[6,32,z],[4,17,z],[-16,16,z],[-19,-5,z]]+pad('F',1)[::-1]
  result['DL3'+s]=pad('F',-1)+[[-354,-6,z],[-367,-3,z],[-371,17,z],[-396,20,z],[-396,45,z]]+pad('L',1)[::-1]
  result['DL1'+s]=pad('R',1)+[[6,373,z],[-11,374,z],[-20,375,-54-d*1.15],[-20,395-d*1.35,-72],[-20,395-d*1.35,-448],[-24,385-d*1.5,-469],[-17.95+d*.45,376.25-d*1.25,-481],[-17.95+d*.45,376.25-d*1.25,-541],[-52,350,-557-d*1.3],[-65,298,-557-d*1.3],[-158,298,-557-d*1.3],[-191,270,-557-d*1.3],[-191,213,-553-d*1.3],[-180,202.57,-553-d*1.3],[-168.346+1.35*d,202.57,-553-d*1.3],[-168.346+1.35*d,202.57,-535.6]]
 return {k:np.array(p,float) for k,p in result.items()}
if __name__=='__main__':
 import pickle,trimesh as tr
 from scipy.spatial import cKDTree
 from collections import defaultdict
 import csv
 obs=pickle.load(open('../.working-loom/obs.pkl','rb'))
 for j in ['10','40','41']:
  for ii,k,c,b,m in pickle.load(open('../.working-dd15/hw/'+j+'.pkl','rb')):
   if m.bounds[1,2]>-470:obs[j+'_'+str(ii)]=(m.vertices,m.faces)
 for k,v,f,c in pickle.load(open('../.vision/imx.pkl','rb'))+pickle.load(open('../.vision/tune/G.pkl','rb')):obs[k]=(v,f)
 for camera in "CEFG":
  for k,v,f,c in pickle.load(open("../.vision/id72/r7/"+camera+".pkl","rb")):obs[camera+"7 "+k]=(v,f)
 segs=defaultdict(list)
 for row in list(csv.reader(open('../outputs/R2 250/Full Onshape wiring/68 R2 channels.csv')))[1:]:
  if row[0] not in ['Plug','Strap','Mock']:segs[row[1]].append(np.array(row[6:9],float))
 def line(a,b):return np.linspace(a,b,max(2,int(np.linalg.norm(a-b)*3)))
 def pts(p):return np.vstack([line(a,b)for a,b in zip(p,p[1:])])
 wire=cKDTree(np.vstack([pts(p)for p in segs.values() if len(p)>1]))
 R=routes()
 for k,p in R.items():
  q=pts(p);print(k,q[cKDTree(pts(R[k[:-1]+('P' if k[-1]=='N'else 'N')])).query(q)[0].argmin()].round(2),'pair min',cKDTree(pts(R[k[:-1]+('P' if k[-1]=='N'else 'N')])).query(q)[0].min(),'wire clashes',q[wire.query(q)[0]<1.7][::5].round(1)[:20])
  for name,(v,f)in obs.items():
   if not len(v):continue
   a=q[((q>v.min(0)-1)&(q<v.max(0)+1)).all(1)]
   if not len(a):continue
   m=tr.Trimesh(v,f,process=False)
   from scipy.spatial import cKDTree
   if len(f)>25000:
    vf=v[f];sel=((vf.max(1)>a.min(0)-2)&(vf.min(1)<a.max(0)+2)).all(1)
    if not sel.any():continue
    m=tr.Trimesh(v,f[sel],process=False);m.remove_unreferenced_vertices()
   b=tr.proximity.closest_point(m,a)[1]
   if b.min()<.85:print(name[:26],a[b<.85][[0,-1]].round(2).flatten())
