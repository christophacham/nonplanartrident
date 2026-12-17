from make import *
import pickle
def mesh(g):
 v,f=g.tessellate(.08,.16);return tm.Trimesh([x.toTuple()for x in v],f,process=False)
def cm(ms):
 c=tm.collision.CollisionManager()
 for i,m in ms:c.add_object(str(i),m)
 return c
frame=pickle.load(open('../.working-dd15/hw/10.pkl','rb'))
frame=cm([(str(i)+' '+str(n)[:18],m) for i,n,c,b,m in frame if b[4]>145 and b[5]>-195])
cable=cq.Shape.importBrep('../.work-head-select/cache/h1.brep')
for i,(n,g,_) in enumerate(kit[:8]):
 m=mesh(g)
 print(i,'frame',frame.min_distance_single(m,return_name=True),frame.in_collision_single(m,return_names=True)[1])
 if i<6:
  for j in range(i+1,8):
   h=kit[j][1];a,b=bb(g);q,v=bb(h)
   if (a>=v-.001).any()or (q>=b-.001).any():continue
   if j in (6,7) and i in (0,3,4,5):print(i,j,'gap',cm([(0,m)]).min_distance_single(mesh(h)))
   elif i<3: print(i,j,'overlap',sum(s.Volume()for s in g.intersect(h).Solids()))
print('tube to braid',cm([(0,mesh(kit[6][1]))]).min_distance_single(mesh(kit[7][1])))
