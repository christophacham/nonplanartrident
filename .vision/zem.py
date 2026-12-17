"""ZEMNIO 2MP / short barrel. All dimensions mm. Local +z goes from lens toward cable."""
import cadquery as cq, numpy as np, math, csv, pickle
from pathlib import Path
X,Y,Z=np.eye(3)
out=Path('../outputs/R2 250/ZEMNIO CEF')
out.mkdir(parents=True,exist_ok=True)
pr=out/'Print';pr.mkdir(exist_ok=True)
xyz={'C':([-96,366,-197],206.4,3), 'E':([-352,17.4,-202.6],46.8,3.8),'F':([-38,17.4,-202.6],-46.8,3.8)}
metal='94a4ac';graph='263342';body='19212b';ring='445260';accent='d82b34';glass='148b9a'
def unit(p):return p/np.linalg.norm(p)
def axes(k):
 p,a,t=xyz[k];a,t=np.radians([a,t])
 f=np.array([np.sin(a)*np.cos(t),np.cos(a)*np.cos(t),-np.sin(t)])
 r=np.array([np.cos(a),-np.sin(a),0])
 return np.array(p,float),np.stack([r,np.cross(r,f),-f],1)
def plane(p,x,n):return cq.Plane(origin=tuple(p),xDir=tuple(x),normal=tuple(n))
def B(p,s,r=0,x=X,n=Z):
 a=cq.Workplane(plane(p,x,n)).box(*s)
 if r:a=a.edges(cq.selectors.ParallelDirSelector(cq.Vector(*n))).fillet(r)
 return a.val()
def cylinder(r,z,l):return cq.Solid.makeCylinder(r,l,(0,0,z))
def cyl(p,n,r,l):return cq.Solid.makeCylinder(r,l,tuple(p),tuple(n))
def arc(s,r):return s.fillet(r,s.Edges())
def camera():
 # Assumed body and axial stack. Only width, height and nominal overall depth published.
 yield 'Case',B([0,0,18.65],[15,15,6.7],.85),body
 yield 'Back shell',B([0,0,14.65],[14.9,14.9,1.3],.8),ring
 yield 'Barrel boss',cylinder(6.6,11,3),body
 b=cylinder(7,8.35,2.65)
 cutters=[cyl([7.1*np.cos(t),7.1*np.sin(t),8.2],Z,.39,3) for t in np.arange(28)*np.pi/14]
 yield 'Focus ring',b.cut(*cutters),ring
 yield 'Thread major diameter',cylinder(5.7,6.25,2.10),body
 yield 'Lens rim',cylinder(6.7,0,6.25).cut(cylinder(5.83,-.1,1.1)),graph
 yield 'Front element',cylinder(5.70,.18,.82),glass
def web():
 # U-section on both sides of the cable, lead slot exits on either side.
 sleeve=B([0,0,19.3],[19.6,19.6,13.8],1.65)
 sleeve=sleeve.cut(B([0,0,20.5],[15.55,15.55,13.0]))
 sleeve=sleeve.cut(cylinder(8.0,11,3.3))
 # Rear-loading and side cable slots, 7 mm tall
 sleeve=sleeve.cut(B([0,0,22.3],[24,7.0,13.4]))
 # sliding keeper groove, closed front, open back
 return sleeve
def cutgate(b):
 return b.cut(B([0,0,23.3],[26,17.25,2.0]))
def keeper():
 return B([0,0,23.3],[19.4,16.8,1.6],.38).cut(B([5.5,0,23.3],[11,6,4]).fuse(cylinder(3,21,5)))
def cradle(k):
 p,R=axes(k);tr=plane(p,R[:,0],R[:,2]).location
 shoe=web().moved(tr)
 if k!='C':
  n=X if k=='E' else -X
  a=np.array([-380 if k=='E' else -10.0003,0,-225.0])
  plate=B(a+n*2,[30,16,4],2,x=Z,n=n)
  holes=[a+i*Z for i in (-10,3)]
  boss=B(a+n*9.9+Z*12.5+Y*3.3,[12,17.5,5.4],1.35,x=Y)
  riser=B(a+n*3.3+Z*11+Y*1,[6.6,13.8,7],1.2)
  pad=plate.fuse(riser,boss)
  # Recessed landing on bottom of camera
  ledge=B([0,-10.6,18.1],[14.5,4.2,8.4],.8,x=X,n=Y).moved(tr)
  pad=pad.fuse(ledge)
 else:
  n=-Z
  a=np.array([-124.,386.,-170.000001])
  holes=[a+i*X for i in (-10,10)]
  plate=B(a+n*2,[30,13,4],2)
  # narrow angled link from the clear slot to the centre of the upper carrier
  s=a-14*Z-10*Y
  e=p+R@np.array([0,13.8,18.3])
  delta=e-s;delta[2]=0
  link=B(s+delta*.5,[np.linalg.norm(delta)+6,6.4,5.5],2.2,x=unit(delta))
  pad=plate.fuse(B(a-9*Z,[8,8,13],1.4),B(a-5*Y-14*Z,[7,16,5.5],1.6),link)
  z0=(p+R@np.array([0,9,18.3]))[2]
  arm=B([e[0],e[1],(s[2]+z0)/2],[10,6,s[2]-z0+1],1.2,x=R[:,0])
  pad=pad.fuse(arm)
 # pierce the gate through the whole fixture after union
 b=pad.fuse(shoe)
 b=b.cut(B([0,0,22],[15.55,15.55,16]).moved(tr))
 b=b.cut(B([0,0,23.3],[24,17.25,2]).moved(tr))
 for o in holes:b=b.cut(cyl(o-n,n,1.75,8))
 return b.clean(),holes,n,tr
def screws(h,n):
 for j,a in enumerate(h):
  x=X if n[2] else Z
  s=cyl(a-4*n,n,1.49,8).fuse(cyl(a+4*n,n,2.8,1.7))
  s=s.fillet(.85,[e for e in s.Edges() if np.dot(np.array(e.Center().toTuple())-a,n)>5.69])
  s=s.cut(cq.Workplane(plane(a+4.55*n,x,n)).polygon(6,2.31).extrude(2).val())
  yield 'M3x8 '+str(j+1),s,metal
  yield 'Slot nut '+str(j+1),B(a-3.1*n,[9.8,7.8,2.2],.55,x=x,n=n).cut(cyl(a-6*n,n,1.51,6)),ring
def meshes(k):
 b,holes,n,t=cradle(k)
 yield 'Mount',b,graph
 yield 'Keeper',keeper().moved(t),accent
 for name,s,c in camera():yield name,s.moved(t),c
 yield from screws(holes,n)
def box(g):
 b=g.BoundingBox()
 return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
def tess(g):
 v,f=g.tessellate(.015,.16)
 return np.array([p.toTuple()for p in v]),np.array(f)
def check():
 import trimesh as tm
 from trimesh.collision import CollisionManager
 v,f=pickle.load(open('../.feed43/motion/corner/render.pkl','rb'))['fixed'];v=v[:,:3]
 for k in xyz:
  p,R=axes(k)
  ix=f[(np.linalg.norm(v-p,axis=1)<100)[f].any(1)]
  # remove intended 2020 contact patches for clearance screening
  if k=='C':ix=ix[(v[ix,2].min(1)<-170.01)]
  elif k=='E':ix=ix[~((v[ix,0].max(1)<-379.99)&(v[ix,1].max(1)<10.01)&(v[ix,2].max(1)<-188.5))]
  else:ix=ix[~((v[ix,0].min(1)>-10.01)&(v[ix,1].max(1)<10.01)&(v[ix,2].max(1)<-188.5))]
  m=tm.Trimesh(v,ix,process=False);m.remove_unreferenced_vertices()
  cm=CollisionManager();cm.add_object('static',m)
  items=list(meshes(k));print('Mount',k,flush=True)
  b,holes,n,t=cradle(k)
  for a in holes:
   for name,g,_ in items[:9]:
    q=g.intersect(cyl(a+5.8*n,n,2,45)).Volume()
    if q>0.001:print("driver clash",a,name,q,flush=True)
  for j,(name,g,c) in enumerate(items):
   assert g.isValid()
   q=tm.Trimesh(*tess(g),process=False)
   ds=cm.min_distance_single(q)
   if j<3 or ds<2:print(name,len(g.Solids()),box(g).flatten().round(2),round(ds,2),flush=True)
   for n,b,_ in items[:j]:
    if np.min(np.minimum(box(g)[1],box(b)[1])-np.maximum(box(g)[0],box(b)[0]))>1e-5:
     vol=g.intersect(b).Volume()
     if vol>1e-5:print('overlap',name,n,vol,flush=True)
if __name__=='__main__':check()
