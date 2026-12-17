import numpy as np,pickle,trimesh as tm
from trimesh.collision import CollisionManager
from pathlib import Path
import csv
from bounds import load,bounds
read=lambda x:pickle.load(open(x+'.pkl','rb'))
out=Path('../outputs/R2 250/Rear camera 73')
def m(v,f):
 a=tm.Trimesh(vertices=v[:,:3],faces=f,process=False);a.remove_unreferenced_vertices();return a
cam=CollisionManager();rec=read("p73")
for name,v,f,c in rec:cam.add_object(name,m(v,f))
def meas(g,T=None):return cam.min_distance_single(g,T,return_name=True)
def shift(x,y,z):return tm.transformations.translation_matrix([x,y,z])
def region(v,f,x=[-182,-51],y=[310,415],z=[-299,-138]):
 q=v[f,:3];sel=np.all((q.max(1)>np.array([x[0],y[0],z[0]]))&(q.min(1)<[x[1],y[1],z[1]]),1)
 if sel.any():return m(v,f[sel])
report=[]
def put(key,d,n,other=''):
 report.append((key,round(d,3),n,other));print(*report[-1],flush=True)
for i,n,v,f,c in read('phead-select'):
 g=region(v,f)
 if g:put(n,*meas(g))
for i,n,c,b,a in load('.working-dd15/hw/10'):
 if 157<=i<=271 or 287<=i<=292 or 334<=i<=346 or i==273:continue
 l,h=a.bounds
 if np.min(h-[-158,317,-284])<0 or np.min(np.array([-54,425,-137])-l)<0:continue
 d,name=meas(a)
 if d<13 or i in [668,100]:put(n.split('/')[-1],d,name,'frame '+str(i))
for dz in [0,7.7]:
 ds=[]
 for i,n,v,f,c in read('pbed-select'):
  d,t=meas(m(v,f),shift(0,0,dz));ds.append((d,t,n))
 put('Level hybrid bed '+str(dz),*min(ds))
D=load('.feed43/motion/corner/render')
for k in ['beam','head']:
 v,f=D[k];q=v[f,:3];lo=q.min(1)+[-125 if k=='head' else 0,-122.451,0];hi=q.max(1)+[125 if k=='head' else 0,127.549,0]
 best=[]
 for n,a,b,c in rec:
  d=np.linalg.norm(np.maximum(0,np.maximum(lo-a.max(0),a.min(0)-hi)),axis=1)
  best.append((d.min(),n))
 put(k+' - full XY swept box lower bound',*min(best))
 q=(hi[:,2]>-270)&(lo[:,2]<-134)&(hi[:,1]>320)&(lo[:,0]<-53)&(hi[:,0]>-158)
 g=m(v,f[q])
 samples=[(*meas(g,shift(x-125,127.549,0)),'X '+str(x)+' Y 250') for x in (range(165,251,1)if k=='head'else [125])]
 put(k+' - rear edge sampled',*min(samples))
w=read('p65')
if w:put('wiring 65 - local sample',*min((*meas(m(v,f)),n) for n,v,f in w))
else:print('no wire 65 in region')
with open(out/'Clearances.csv','w')as f:
 w=csv.writer(f);w.writerow(['Compared to','Clearance mm','Closest item','Details']);w.writerows(report)
