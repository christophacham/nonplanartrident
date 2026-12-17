from see import *
import csv,itertools
def manager(items):
 m=tm.collision.CollisionManager()
 for n,g in items:m.add_object(str(n),g)
 return m
st=tm.load(next(out.glob('*.stl')))
print('Print',st.is_volume,len(st.split()),st.volume,st.extents)
assert st.is_volume and len(st.split())==1
for file in out.glob('*.step'):
 s=cq.importers.importStep(str(file)).solids().vals()
 print(file.name,len(s),[round(g.Volume(),3) for g in s],all(g.isValid() for g in s))
 assert all(g.isValid() for g in s)
for ((n,g,c),(n2,g2,c2)) in itertools.combinations(bits,2):
 assert abs(g.intersect(g2).Volume())<.0001
near=manager([(n,g.copy().apply_translation(-datum)) for n,g in f.items() if n.startswith('10/') and n!='10/480' and g.bounds[0,0]<-315 and g.bounds[0,1]<100 and g.bounds[1,2]>-160])
post=manager([('480',f['10/480'].copy().apply_translation(-datum))])
print('frame',[(near.min_distance_single(m,return_name=True),post.min_distance_single(m)) for _,m in kit])
K=manager([(i,g)for i,(_,g)in enumerate(kit)])
H=manager([(i,m) for i,(c,m)in enumerate(head) if m.bounds[0,0]<-25 and m.bounds[1,2]>70])
B=kit[0][1]
print('fork clear to shared, fan and left shroud by X',min(-g.bounds[1,0] for c,g in kit)+min(m.bounds[0,0] for c,m in head if m.bounds[1,2]>79))
print('entry lever gap',min(K.min_distance_single(v,transform=T([x,1,0])) for x in np.linspace(2,18,65)))
log=[]
for a in np.linspace(0,19,77):
 g=arm(a);y=4-g.bounds[1,1]
 q=g.apply_translation([2,y,0])
 contact=K.min_distance_single(q)
 assert abs(contact)<.001 and not K.in_collision_single(q,transform=T([0,-.005,0]))
 x=q.vertices[q.vertices[:,1]>3.99,0]
 log.append([a,y-4.080155,min(x),max(x),contact, H.min_distance_single(B,transform=T([-2,-y,0]))])
print('range',np.min(log,0),np.max(log,0))
with open(out/'Contact.csv','w')as fp:
 w=csv.writer(fp);w.writerow(['Trial lever degrees','Rearward mm from contact','Contact min X from bed left mm','Contact max X from bed left mm','Gap to pad mm','Gap to adjacent head parts mm'])
 w.writerows(np.round(log,5))
for a,b in [([-310,-246,80],[-41,11.15,90.8]),([-310,-246,80],[-32.5,-11,90.8])]:
 m=mesh(cq.Solid.makeBox(*np.subtract(b,a).tolist(),tuple(a)))
 print('lever clearance outside keep-out',manager([('lever',v)]).min_distance_single(m))
print('4010 fans and ducts top',max(g.bounds[1,2] for c,g in head[-6:-2]))
