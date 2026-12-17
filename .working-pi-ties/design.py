from pathlib import Path
import cadquery as cq,trimesh as tr,numpy as np,sys
from shapely.geometry import Polygon
ref=Path('../.working-fascia/build')
out=Path('../outputs/R2 250/Curved front')
kit=Path('kit')
z=-574.4
# X at the left and right mouths, Y of tunnel. Relative to front midplane.
sites=[(-133.6,-116.35,5.1),(-112.5,-98.5,-1.65)]
def box(x,X,y,Y,Z,H):return cq.Solid.makeBox(X-x,Y-y,H-Z,(x,y,Z))
def roundoff(a,xy,r):
 edges=[]
 for p in xy:
  g=min(a.Edges(),key=lambda e: np.linalg.norm(np.array(e.Center().toTuple())-p))
  assert (np.linalg.norm(np.array(g.Center().toTuple())-p)<.002),(p,g.Center())
  edges.append(g)
 return a.Solids()[0].fillet(r,edges)
def cutter(l,r,y):
 a=box(l-1.25,r+1.25,y-2.4,y+2.4,z-4.7,z+2)
 b=box(l+1.25,r-1.25,y-3,y+3,z-2.2,z+3)
 a=a.cut(b).clean()
 a=roundoff(a,[(x,y,z-4.7) for x in (l-1.25,r+1.25)],4.05)
 return roundoff(a,[(x,y,z-2.2) for x in (l+1.25,r-1.25)],1.55)
def cut(geom):
 tools=[cutter(*loc) for loc in sites]
 u=geom.cut(*tools).clean()
 u=roundoff(u,[(x+d,y,z) for l,r,y in sites for x in (l,r) for d in (-1.25,1.25)],.35).clean()
 print('volume before/after',geom.Volume(),u.Volume(),geom.Volume()-u.Volume(),'valid',u.isValid(),len(u.Solids()),len(u.Shells()),flush=True)
 assert u.isValid() and len(u.Solids())==len(u.Shells())==1
 return u
def build(name):
 q=cq.Shape.importBrep(str(ref/('rim2.brep' if name=='new' else 'rimblack.brep')))
 u=cut(q)
 u.exportBrep(name+'.brep');u.exportStl(name+'.stl',tolerance=.011,angularTolerance=.12,relative=False)
 print('mesh',tr.load(name+'.stl').is_volume)
def tie(site,left=0,right=0,h=14,w=3.6,t=1.4):
 l,r,y=site
 def edge(delta):
  X=l+3.4;X2=r-3.4;rad=3.4+delta
  a=np.linspace(0,np.pi/2,42)
  return [(l-delta+left,h)]+[(X-rad*np.cos(v),-.05-rad*np.sin(v)) for v in a]+[(X2+rad*np.sin(v),-.05-rad*np.cos(v)) for v in a]+[(r+delta+right,h)]
 a=edge(t/2);b=edge(-t/2)
 m=tr.creation.extrude_polygon(Polygon(a+b[::-1]),w,engine='earcut')
 m.apply_transform(tr.transformations.rotation_matrix(np.pi/2,[1,0,0]));m.apply_translation([0,y+w/2,z])
 return m
def cablecheck():
 cms=[]
 for i in range(4):
  w=tr.load(ref/f'../w{i}.stl')
  cm=tr.collision.CollisionManager();cm.add_object(str(i),w);cms.append(cm)
 for j,site in enumerate(sites):
  for d in [0,-1,-2,-3,-4]:
   t=tie(site,0,d) if j==0 else tie(site,d,-d)
   print(j,d,[(round(c.min_distance_single(t),3),c.in_collision_single(t)) for c in cms])
if __name__=='__main__':
 for a in sys.argv[1:]:
  if a=='tie':cablecheck()
  else:build(a)
