from evaluate import *
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
a=np.load('motion496.npz')
def profile(g):
 v=np.diff(g,axis=0);l=np.linalg.norm(v,axis=1);u=v/l[:,None]
 return np.r_[0,l.cumsum()],min(.5*(l[1:]+l[:-1])/np.linalg.norm(np.diff(u,axis=0),axis=1).clip(1e-7))
def cable(P,xy):
 # Position along hose from boot. Gap between paired centerlines is 15.6 mm.
 T=normal(np.gradient(P,axis=0))
 V=np.zeros_like(P);V[0]=[0,0,-1]
 for k,t in enumerate(T[1:],1):
  n=V[k-1]-V[k-1].dot(t)*t;V[k]=n/np.linalg.norm(n)
 W=np.cross(T,V)
 angle=np.arctan2(-W[-1,0],-V[-1,0])
 s,R=profile(P)
 turn=angle*(s/s[-1])
 offset=np.cos(turn[:,None])*V+np.sin(turn[:,None])*W
 # use the positions of the three clips and rear keeper drawn in CAD
 stations=np.array([74.44,166.44,258.42,477.37])
 def probe(y):return np.stack([np.interp(y,s,a) for a in P.T],-1)
 def normat(y):return np.stack([np.interp(y,s,a) for a in offset.T],-1)
 pts=probe(stations)+15.6*normat(stations)
 boot=np.r_[xy,0]+np.array([-196.914,212.701,-63.309])
 tail=[-157.6,363.4,-160]
 via=np.vstack([boot,pts,tail])
 chord=np.linalg.norm(np.diff(via,axis=0),axis=1)
 return chord,pts,via,s
if __name__=='__main__':
 records=[];shortest=[];cp=[];lead=[]
 for xy,g in zip(a['xy'],a['ctrl']):
  p=fine@g;ch,pts,via,s=cable(p,xy)
  minlead=ch[0]+(s[-1]-74.44)
  shortest.append(ch);cp.append(pts);lead.append(minlead)
  records.append([*(xy+[125,122.451]).round(2),*ch.round(2),round(sum(ch),2),round(minlead,2)])
 mat=np.array(shortest);print('chords',mat.min(0),mat.max(0),'max total chord',mat.sum(1).max(),'lead conservative',min(lead),max(lead))
 with open(out/'Cable span check.csv','w') as f:
  w=csv.writer(f);w.writerow(['Bed X','Bed Y','Boot to clip 1 direct','Clip 1 to 2 direct','Clip 2 to 3 direct','Clip 3 to keeper direct','Keeper to rear datum direct','Total of chords','First chord plus remaining hose centerline'])
  w.writerows(records)
 np.save('clipPts.npy',np.array(cp))
