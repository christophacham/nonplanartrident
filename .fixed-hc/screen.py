from chfit import *
import fcl
from itertools import combinations
def BV(m):
 b=fcl.BVHModel();b.beginModel(len(m.faces),len(m.vertices));b.addSubModel(np.ascontiguousarray(m.vertices,dtype=float),np.ascontiguousarray(m.faces,dtype=np.int32));b.endModel();return fcl.CollisionObject(b)
def gap(a,b):
 return round(max(0.,fcl.distance(a,b,fcl.DistanceRequest(),fcl.DistanceResult())),4)
def old():
 dic=pickle.load(open(cp/'context.pkl','rb'))
 return {i:dic[('H'+str(i)) if i<90 else ('C'+str(i-90))]for i in head if i<100}|{i:mesh(cand(i)) for i in [100,101,102,103]}|{'Neb':dic['Nebula']}
def cm(d):return {i:BV(m) for i,m in d.items()}
def tight(a,b,lim=1):
 for k,u in a.items():
  for j,v in b.items():
   dist=gap(u,v)
   if dist<lim:print(k,j,dist,flush=True)
def Hmes(z=-.64,r=180):
 return {f'h{i}':tm.load(dd/'heatcore'/f'H{i}.stl').apply_transform(tm.transformations.rotation_matrix(np.deg2rad(r),[0,0,1])).apply_translation([0,0,z])for i in range(20)}
def cone(m):
 v=m.vertices; x,y,z=v.T;R=np.hypot(x,y)-.75;ang=np.where((R>.0001)&(z>0.001),np.degrees(np.arctan2(z,R)),90.);return round(ang.min(),4),v[ang.argmin()].round(4)
if __name__=='__main__':
 c={f'c{i}':mesh(ch(i))for i in chList};h=old()
 pickle.dump((c,h),open('check.p','wb'))
 aa,bb=cm(c),cm(h);tight(aa,bb,1.5)
 for z in [-.64,-2.8,-4.0]:
  t=Hmes(z)
  print('hot',z,flush=True)
  tight(cm(t),{k:v for k,v in bb.items()if k!=4},3.0)
  print('cone',min((cone(m.copy().apply_translation([0,0,-z]))[0],k)for k,m in (h|t|c).items()))
 for i,m in Hmes(0).items():
  if cone(m)[0]<30:print(i,cone(m))
