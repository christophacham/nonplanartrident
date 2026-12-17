from loadcad import *
import trimesh as tm
from trimesh.transformations import translation_matrix as T
def mesh(g):
 v,f=g.tessellate(.03,.15)
 return tm.Trimesh(np.array([x.toTuple()for x in v]),f,process=False)
def mgr(d):
 c=tm.collision.CollisionManager()
 for k,v in d.items():c.add_object(k,v)
 return c
O=np.array([-195.004,153.251,-204.809])
base=np.array([60.5,30.95,0])
def sets():
 ref=pickle.load(open('../.working-wire-motion/newhead.pkl','rb'))
 fixed={n:tm.Trimesh(v,f,process=False) for n,(v,f)in ref.items()if not n.startswith('rail') and n not in ('31_57','35_0','35_1','35_2','35_3')}
 air={n:tm.Trimesh(*ref[n],process=False)for n in ('35_0','35_1','35_2','35_3')}
 fan={k:mesh(cq.Shape.importBrep('../.working-cpap/'+k+'.brep'))for k in ['31_3','31_7']}
 for i in [33,34]:
  g=tm.load(next(root.glob(str(i)+' *.stl')))
  print(i,g.bounds,g.is_volume)
  if g.centroid[0]<-100:g.apply_translation(-O)
  fan[str(i)]=g
 for k,v in fan.items():print('fan geometry',k,v.bounds)
 return fixed,air,fan
if __name__=='__main__':
 fixed,air,fan=sets()
 ref=load('d');s=mesh(ref[9][1]).apply_translation([380,0,204.809]-base if False else np.array([380,0,204.809])-base-[11,0,11])
 print('contact slider deployed bounds',s.bounds)
 for title,model in [('CPAP',air),('4010 cooling',fan),('shared',fixed)]:
  c=mgr(model)
  print(title,'slider gap at original drive point',c.min_distance_single(s,return_name=True))
  for x in [0,5,11,17,21]:
   print('screw up +11, approach along x',x,c.min_distance_single(s,T([11-x,0,11]),return_name=True))
 print('common board to 4010',mgr({k:v for k,v in fixed.items() if k.startswith('35_')}).min_distance_other(mgr(fan),return_names=True))
 print('parked 4010 to 39E',mgr({str(j):mesh(g).apply_translation(-O) for j,(n,g,c) in enumerate(ref)}).min_distance_other(mgr(fixed|fan),return_names=True))
