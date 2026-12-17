from fit import *
import cadquery as cq,pickle,trimesh as tm
from trimesh.collision import CollisionManager
from itertools import combinations
m=cq.Assembly.load(str(out/'80F Wired assembly.step'))
S={};M={}
for g,k,t,c in m:
 s=g.moved(t);p,f=s.tessellate(.02,.25);p=np.array([x.toTuple()for x in p]);k=k.split('/')[-1];S[k]=s;M[k]=tm.Trimesh(p,f,process=False)
for k,l in combinations(S.keys(),2):
 a,b=S[k],S[l]
 if not (M[k].bounds[1]>=M[l].bounds[0]).all() or not (M[l].bounds[1]>=M[k].bounds[0]).all():continue
 vol=a.intersect(b).Volume()
 if vol>.002:print('intersection',k,l,vol,flush=True)
V=np.load('wire2.npy');V=V[(V[:,2]>-105)&(V[:,1]<310)&(V[:,0]<-300)]
sc=CollisionManager()
for cam in 'CEFG':
 for k,v,f,c in pickle.load(open('../.vision/id72/r7/'+cam+'.pkl','rb')):sc.add_object(cam+k,tm.Trimesh(v,f,process=False))
for k,m in M.items():
 a,b=m.bounds
 w=V[((V>a-40)&(V<b+40)).all(1)]
 if len(w):
  d=np.linalg.norm(np.maximum(np.maximum(a-w,w-b),0),axis=1);w=w[np.argsort(d)[:250]]
  print(k,'cameras',round(sc.min_distance_single(m),2),'hose',round(tm.proximity.closest_point(m,w)[1].min(),3))
