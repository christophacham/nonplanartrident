import pickle,numpy as np,trimesh as tm,cadquery as cq
def mesh(g):
 v,f=g.tessellate(.05,.14);return tm.Trimesh([x.toTuple() for x in v],f,process=False)
head=tm.collision.CollisionManager()
for k,(v,f)in pickle.load(open('../.working-wire-motion/newhead.pkl','rb')).items():
 if k not in ('31_57','35_0','35_1','35_2','35_3'):head.add_object(k,tm.Trimesh(v+[-195.004,153.251,-204.809],f,process=False))
for i in (0,3,4,5,6,7):
 g=mesh(cq.Shape.importBrep(str(i)+'.brep'))
 print(i,head.min_distance_single(g,return_name=True),head.in_collision_single(g,return_names=True))
 if i==7:
  h=cq.Shape.importBrep('../.work-head-select/cache/f5.brep')
  print('PTFE length delta',(cq.Shape.importBrep('7.brep').Volume()-h.Volume())/7.6576)
