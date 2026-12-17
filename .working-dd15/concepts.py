import manifold3d as md, numpy as np, trimesh as tm, os
from pathlib import Path
from scipy.interpolate import PchipInterpolator
from scipy.spatial import cKDTree
from math import pi
from shapely.geometry import Polygon
import shapely as sp
project=Path(os.environ['ROOT'])
model=tm.load('clean16.stl')
center=-.02970
front=round(float(model.bounds[0][1]),6)
def man(m):return md.Manifold(md.Mesh(m.vertices.astype('f'),m.faces.astype('uint32')))
def tri(v):
 d=v.to_mesh();return tm.Trimesh(d.vert_properties[:,:3],d.tri_verts,process=True)
def profile(name):
 # X, height above the model datum, from centre to the right-hand cheek
 half=[]
 def b(a,c,d,e,n=100):
  t=np.linspace(0,1,n,endpoint=False)[:,None]
  half.extend(((1-t)**3*a+3*(1-t)**2*t*c+3*(1-t)*t*t*d+t**3*e).tolist())
 def l(a,c):half.append(a)
 if name=='A':
  b([0,16.96],[4.8,16.96],[7.4,15],[10.74,15])
  b([10.74,15],[12.4,15],[14.05,14.74],[15.9,14.74])
  b([15.9,14.74],[19.,14.74],[19.64,17.18],[22.2,17.94])
  b([22.2,17.94],[26.25,19.142],[30.5,19.62],[30.5,24.68])
 elif name=='B':
  b([0,18.34],[7,18.34],[10.2,13.93],[17.87,13.93])
  b([17.87,13.93],[25.22,13.93],[30.5,16.15],[30.5,24.68])
 elif name=='C':
  l([0,17.64],[5.25,17.64])
  b([5.25,17.64],[6.7,17.64],[6.9,17.51],[8.20,16.86])
  l([8.2,16.86],[11.16,15.38])
  b([11.16,15.38],[12.55,14.685],[12.73,14.63],[14.18,14.63])
  l([14.18,14.63],[21.15,14.63])
  b([21.15,14.63],[22.2,14.63],[22.56,14.8],[23.34,15.58])
  l([23.34,15.58],[29.56,21.8])
  b([29.56,21.8],[30.4,22.64],[30.5,22.94],[30.5,24.68])
 half.append([30.5,24.68])
 xz=np.vstack((np.array(half[:0:-1])*[-1,1],half))
 xz=sp.LineString(xz).simplify(.0009).coords
 return np.array(xz)
def box(x0,x1,y0,y1,z0,z1):
 return md.Manifold.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))
def extrusion(points,lo,hi):
 a=md.CrossSection(np.asarray(sp.orient_polygons(Polygon(points)).exterior.coords)[:-1])
 return a.extrude(hi-lo).rotate((90,0,0)).translate((center,hi,0))
def loftborder(xz,bev):
 tang=np.diff(xz,axis=0);tang=tang/np.linalg.norm(tang,axis=1)[:,None]
 d=np.array([*([tang[0]]),*((tang[1:]+tang[:-1])*.5),tang[-1]])
 normal=np.c_[-d[:,1],d[:,0]]/(d*d).sum(axis=1)[:,None]
 points=[]
 for y,dist in [(front-1.0,bev+1.0),(front+bev,0.),(-26.,0.)]:
  x1=xz+normal*dist
  points.append(np.array([(x+center,y,h) for x,h in x1]+[(x1[-1,0]+center,y,30),(x1[0,0]+center,y,30)]))
 n=len(points[0]);faces=[]
 for j in range(len(points)-1):
  for i in range(n):
   k=(i+1)%n
   faces.extend([[j*n+k,j*n+i,(j+1)*n+i],[j*n+k,(j+1)*n+i,(j+1)*n+k]])
 for a in (0,len(points)-1):
  p=points[a][:,[0,2]].copy()
  for f in md.triangulate([p]):
   faces.append(list(np.array(f if a==0 else f[::-1])+a*n))
 m=tm.Trimesh(np.vstack(points),faces)
 assert m.is_volume, (m.volume,m.is_watertight,m.is_winding_consistent)
 return man(m)
def cutbore(sign):
 x=sign*16.28+center
 def cyl(y,z,r1,r2):return md.Manifold.cylinder(z-y,r1,r2,192).rotate((-90,0,0)).translate((x,y,19.448))
 return cyl(front-1,front+.40,4.4,3)+cyl(front+.40,-25,3,3)
def draft(name):
 p=profile(name)
 bev=dict(A=.20,B=.43,C=.45)[name]
 mask=loftborder(p,bev)
 print(name,mask.status(),mask.volume(),flush=True)
 # The front skin sits to the front of the original blower housings and keeps their seating planes.
 region=extrusion([[-31,27.65],[-22.3,27.65],[-20.7,20.6],[20.7,20.6],[22.3,27.65],[31,27.65],[31,11],[-31,11]],front,-28.4042)
 region+=box(center-20.43,center+20.43,front,-27.119,12.7,20.60)
 face=mask^region
 face=face-cutbore(-1)-cutbore(1)
 # retaining stock upper face, lowering only the bottom lip
 v=man(model)
 # remove old lower skin where the new one rises above it
 void=box(-30.535,30.475,front-.2,-27.101,11.,25.4)-mask
 v=(v-void)+face
 # expose the same clearance at the center of the arch to the rear wall
 w=extrusion([*p.tolist(),[31,10],[-31,10]],-27.16,-23.1)^box(-20.62,20.62,-27.18,-23.2,11.0,20.)
 v=v-w
 return v
def assess(name,v):
 m=tri(v)
 print('result',name,v.status(),v.volume(),m.is_volume,m.body_count)
 p=m.vertices.copy();p[:,2]+=.64;r=np.hypot(*p[:,:2].T)-.75
 angs=np.degrees(np.arctan2(p[:,2],r))
 print('cone',angs.min().round(2),p[angs.argmin()].round(2),'margin',np.min(p[:,2]-r*np.tan(np.radians(20.15))).round(3))
 for side in [33,34]:
  d=tm.load(next((project/'outputs'/'R2 250').glob(str(side)+' *.stl')));d.apply_translation([195.004,-153.251,204.809])
  q=v^man(d)
  print('duct',side,round(q.volume(),4))
 m.export('concept'+name+'.stl')
if __name__=='__main__':
 for n in ['A','B','C']:assess(n,draft(n))
