from workspace import *
# DownDraft 250, V21 lever and post datums. Passive kinematic proposal only.
gph='364453';iron='667685';jet='242F3A';crim='D02533'; honey='E39C33'; cyan='008D94';bright='D3DDE4'
shift=np.array([1.,0,1.])
def slide(h):return shift*float(h)
def capsule2(x,z,a,b,y,width,r):return cross(x,z,y,width,a,b,r)
def blank(coords,y,d,r=0):
 g=xz(coords,y,d)
 if r:g=fil(g,r,'|Y')
 return g
def post():
 spine=cham(box((0,-9.35,78.8),(6.0,9.35,153),3.85,'|X'),.43,'>X')
 # web to the upper spring pin and diagonal slide guide
 web=blank([(3,89),(12,89),(37.15,114.15),(37.15,143.7),(31,146.4),(19,143),(3,143)],4.5,5.,2.9)
 web=web.cut(capsule2(10.5,100.5,33.0,123.0,3,8,2.13))
 b=spine.fuse(web).clean()
 for h in (84.9,146.4):b=b.cut(cyl((-1,0,h),X,1.73,10),cyl((5,0,h),X,3.35,38))
 # stop ledge under the heel of the carriage
 b=b.fuse(box((6.45,9.15,91.1),(13.3,14.25,96.5),1.2,'|Y')).clean()
 b=b.fuse(rc(34,139,9.12,3.1,5.4)).clean()
 b=b.cut(rc(34,139,4.1,1.57,11))
 return b
def carriage():
 # insert bosses for two shoulder screws. Lower edge is the hard seating face.
 p=blank([(5,96.5),(14.3,96.5),(31,94.6),(37.45,94.6),(37.45,110.5),(28,110.5),(24.7,114.9),(16.,114.9),(13,111),(4.0,114.8),(4.0,108.2)],9.75,4.25,1.75)
 p=p.fuse(box((27.7,13.6,94.65),(37.45,30.10,100.8),1.6,'|Z')).clean()
 p=p.fuse(rc(33.56,106.4,13.72,3,1.1)).clean()
 p=p.cut(cyl((33.56,27.45,93),Z,1.53,9))
 for x,z in [(11,101),(20,110),(33.56,106.4),(6.8,111.8)]:
  p=p.cut(rc(x,z,8.5,1.52,9))
 p=p.cut(cyl((30,27.45,97.6),X,1.04,10))
 return p
def face():
 # A rib added to the front edge of a revised rigid Crossbow top plate, avoiding the lever and duct.
 a=box((38.56,2,94),(42.16,20.28,122.5),.73,'|Z')
 a=a.fuse(box((40.15,14.35,94),(50.1,19.05,99),1.2,'|Z')).clean()
 # tapered rib
 rib=blank([(41.6,95.5),(50.1,95.5),(50.1,99),(41.6,121.8)],14.35,4.7,.7)
 a=a.fuse(rib).clean()
 return a.cut(cyl((41.98,22.24,93.5),Z,3.11,31))
def spring(a,b,r=1.8,wire=.29,n=13):
 from OCP.gp import gp_Trsf
 u=np.subtract(b,a);l=np.linalg.norm(u);e=u/l
 v=np.array([0.,1.,0.]);w=np.cross(e,v)
 t=np.linspace(0,2*pi*n,16*n+1)
 path=np.array(a)+np.outer(np.linspace(0,l,len(t)),e)+np.outer(r*np.cos(t),v)+np.outer(r*np.sin(t),w)
 return tm.creation.sweep_polygon(__import__('shapely').geometry.Point(0.,0.).buffer(wire,quad_segs=3),path,engine='earcut')
def axes():
 a=fixtures()
 return [(n,g,c) for n,g,c in a[2:6]]
@lru_cache(None)
def bodies():
 f=[('station',post(),gph)]+axes()+[('spring stud',rc(34,139,4.65,1.47,14.15).fuse(rc(34,139,18.8,2.68,1.1)),steel)]
 m=[('shuttle',carriage(),crim),('contact pin',guide(33.56,27.45,82.6,18),steel),
 ('roller',tube((33.56,14.98,106.4),Y,5,1.51,4),bright),
 ('roller screw',rc(33.56,106.4,9.8,1.48,9.36).fuse(rc(33.56,106.4,19.16,2.64,1.53)),iron),
 ('moving stud',rc(6.8,111.8,9.8,1.49,9.0).fuse(rc(6.8,111.8,18.8,2.68,1.1)),steel),
 ('pin clamp',cyl((35.12,27.45,97.6),X,.99,2.25),iron)]
 for x,z in [(11,101),(20,110)]:
  m.append(('guide '+str(x),rc(x,z,2.1,3.3,2.25).fuse(rc(x,z,4.35,2,5.4),rc(x,z,9.75,1.50,4.1)).clean(),iron))
 return f,m,[('striker',face(),honey)]
def meshgroup(l):return {n:mesh(g) for n,g,c in l}
if __name__=='__main__':
 f,m,d=bodies()
 for l in [f,m,d]:
  for i,(n,g,c) in enumerate(l):
   print(n,g.isValid(),len(g.Solids()),bounds(g))
   for j,(k,b,col) in enumerate(l[:i]):
    v=g.intersect(b).Volume()
    if v>.0002:print('HIT',n,k,v)
 for h in [0.,.5,4.,8.,13.]:
  for n,g,c in m:
   s=g.translate(tuple(slide(h)))
   for k,b,col in f:
    v=s.intersect(b).Volume()
    if v>.0002:print('HIT',h,n,k,v)
   for k,b,col in d:
    v=s.intersect(b.translate((h,0,0))).Volume()
    if v>.0002:print('CONTACT SIDE',h,n,k,v)
 print('pad',client.min_distance_single(mesh(face()),return_name=True),client.in_collision_single(mesh(face()),return_names=True))
