import trimesh as tr,pickle,numpy as np,cadquery as cq
def compare(r):
 m=tr.collision.CollisionManager()
 for k,v,f,c in r:m.add_object(k,tr.Trimesh(v,f,process=False))
 for p,b in [([-41,410.15,-265],[10,8.3,360]),([14,390,-265],[8.3,10,360])]:
  print(p,m.min_distance_single(tr.creation.box(b).apply_translation(p),return_name=True))
compare(pickle.load(open('../.vision/tune/G.pkl','rb')))
g=cq.importers.importStep('../.vision/id72/r4/G mounted.step')
def mesh(s):
 v,f=s.tessellate(.1,.3);return np.array([a.toTuple()for a in v]),f
compare([(str(j),*mesh(s),0) for j,s in enumerate(g.solids().vals())])
