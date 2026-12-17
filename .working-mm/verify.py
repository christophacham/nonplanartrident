from ties import *
import pickle
from base import mesh,box,bounds
from geo import assembly
from collections import Counter
readback()
def zipband(y):
 # Twinned low voltage breakouts share the last two guides before the boot.
 u=box((-256.65,y-1.25,-546.7),(-249.35,y+1.25,-537.3),1.68,'Y')
 v=box((-255.95,y-2,-546.0),(-250.05,y+2,-538.0),.98,'Y')
 w=box((-256.9,y-1.8,-547.25),(-253.2,y+1.8,-545.97),.39,'Y')
 return u.cut(v).fuse(w).clean()
def added():
 return [('Signal loom tie '+str(yy),zipband(yy),'677988') for yy in [352,334]]
def aswire(w):
 v,f=mk(w['points'],w['diameter']*.5)
 return tm.Trimesh(v,f,process=False)
cm=tm.collision.CollisionManager();mm={k:aswire(R[k]) for k in active}
for n,g,c in added():mm[n]=mesh(g)
mm['PL18']=mesh(box((-171.0,244.92,-536.3),(-162.6,249.99,-534.65)))
for k,m in mm.items():cm.add_object(k,m)
print('within set',cm.in_collision_internal(return_names=True)[1])
def check(n,m):
 ok,ids,rec=cm.in_collision_single(m,return_data=True,return_names=True)
 if ok:print('intersect',n,ids,np.round(rec[0].point,2),flush=True)
for k,w in R.items():
 if k not in active:check(k,aswire(w))
a=pickle.load(open('../.working-loom/obs.pkl','rb'))
for k,(v,f)in a.items():
 if (v.min(0)>[-124,383,-506]).any() or (v.max(0)<[-282,239,-551]).any():continue
 g=v[f]
 good=np.logical_and((g.min(1)<[-124,383,-506]).all(1),(g.max(1)>[-282,239,-551]).all(1))
 if good.any():check(k,tm.Trimesh(g[good].reshape(-1,3),np.arange(3*good.sum()).reshape((-1,3)),process=False))
for k,g,c,v,f in pickle.load(open('../.working-bay-review/draw.pkl','rb'))[0]:
 if g=='ties' and k not in ('HX046','HX102','HX262','HX347','HX494','HX495'):check(k,tm.Trimesh(v,f,process=False))
for k in active:
 a=R[k];q=rounded(a['path'],6)
 print('length',k,np.linalg.norm(np.diff(q[1],axis=0),axis=1).sum(),q[2])
