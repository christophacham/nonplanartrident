from calcs import *
from scipy.spatial import cKDTree
import math,sys
exec(open('../.working-seated/scene.py').read().split('from harness import *')[1].split('def audit')[0])
active=cross[8:]
X={};locks={};rads={};ends={}
def route(k,pts,j,lock):
 p=np.array(pts+R[k][j:],float)
 X[k]=p[:,:3];rads[k]=p[:,3];locks[k]=lock;ends[k]=len(pts)
def point(x,y,z,b=6):return [x,y,z,b]
for i in range(2):
 d=i-.5
 k=['LP','LN'][i];x=R[k][0][0]
 route(k,[R[k][0],point(x,256,-414),point(x,256,-512-1.6*d),point(-357,256,-512-1.6*d),point(-342,257,-514-1.6*d),point(-322,257,-514-1.6*d),point(-313,281,-511-1.6*d),point(-297,291,-511-1.6*d)],15,3)
 k=['RP','RN'][i];x=-16.8-1.53*d;a=-28.5-1.53*d
 route(k,[point(x,116,-414,0),point(x,105,-414),point(x,105,-426),point(a,105,-449,9),point(a,105,-516,6),point(a,126,-516),point(-36-1.5*d,135,-512),point(-36-1.5*d,180,-511),point(-36-1.5*d,245,-511),point(-39-1.5*d,273,-511),point(-52,283,-511+1.6*d)],13,5)
 k=['EC1','EC2'][i];x=-70.3;y=367-1.38*d
 route(k,[R[k][0],point(x,R[k][0][1],-448,4),point(x,R[k][0][1],-464),point(x,y,-487),point(x,y,-514-1.4*d),point(-52,y,-514-1.4*d),point(-43,355,-513-1.4*d)],12,5)
 k=['EV1','EV2'][i];x=-67.65;y=365.5-2.52*d
 route(k,[R[k][0],point(x,R[k][0][1],-448,5),point(x,R[k][0][1],-465),point(x,y,-487,7),point(x,y,-510+2.15*d,5),point(-55,y,-510+2.15*d,6),point(-52,350,-510+2.15*d,5),point(-55-2.3*d,329,-511),point(-57-2.3*d,305,-511),point(-57-2.3*d,290,-511)],12,5)
 for power in [0,1]:
  k='K0'+str(2+i+2*power)
  u,v,z,_=R[k][0]; x=-146+(u+165.51);y=366+(v-363.98)
  h=-492+(u+165.51)
  z0=-511.5-(power*2.4)
  a=[R[k][0],point(u,v,h,5.8),point(x,y,h,5.8),point(x,y,z0,7),point(x,346,z0),point(x,334,z0),point(x,315,z0),point(x,302,z0)]
  if not power:route(k,a,21,4)
  else:route(k,a+[point(x-3,293,-518),point(x-3,280,-518)],21 if i==0 else 20,4)
for k in ["K02","K03"]:
 X[k]=np.insert(X[k],8,[-153,300,-514],axis=0);rads[k]=np.insert(rads[k],8,4.);ends[k]+=1
X["K04"]=np.insert(X["K04"],10,[-150,238,-513],axis=0);rads["K04"]=np.insert(rads["K04"],10,5);ends["K04"]+=1
def update(k):
 a=X[k];v=np.diff(a,axis=0);ds=np.linalg.norm(v,axis=1);u=v/ds[:,None]
 f=np.tan(.5*np.arccos(np.clip((u[1:]*u[:-1]).sum(1),-1,1)))
 rb=np.r_[0,np.minimum(rads[k][1:-1],.47*np.minimum(ds[:-1],ds[1:])/np.maximum(f,.00001)),0]
 rb[ends[k]+1:]=rads[k][ends[k]+1:]
 rb[1]=rads[k][1]
 return np.c_[a,rb]
rad={k:float(net[k]['Diameter'])*.5 for k in ids}
def fixed():
 a=[];ind=[]
 for k in ids:
  if k not in active:
   b=rounded(R[k],.22);a.extend(b);ind.extend([k]*len(b))
 return np.array(a),np.array(ind),cKDTree(a)
if __name__=='__main__':
 for k in active:print(k,ends[k],update(k)[:,3].min())
from recheck import tie
def getties():
 data={}
 for k in ['HX458','HX485']:
  t=tie(k);data[k]=(np.array(t.vertices),np.array(t.faces))
 env=globals().copy();env['data']=data
 exec(open('../.working-seated/scene.py').read().split('from harness import *')[1].split('def audit')[0].replace('static.','ex.').replace("data=pickle.load(open('obs.pkl','rb'))",'pass'),env)
 return env['nearest']
aux=getties();oldnear=nearest
def nearest(p):
 a=oldnear(p)
 if -72<p[0]<-47 and 280<p[1]<340:
  b=aux(p)
  if b[0]<a[0]:return b
 return a
