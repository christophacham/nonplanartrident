from pathlib import Path
import math,sys
import cadquery as cq
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.basePen import BasePen
import numpy as np, trimesh as tr
from shapely.geometry import Polygon
from itertools import combinations
from functools import lru_cache
out=Path('../outputs/R2 250/Nonplanar deck');out.mkdir(exist_ok=True)
site='nonplanarslicer.com'
height=-500.
depth=.6
domain=( -121.,44.25,116.)
emblem=(-280.,130.,62.)
def vec(p):return cq.Vector(*p,height)
def wire(edges):
 w=cq.Wire.assembleEdges(edges)
 if not w.IsClosed() or not w.isValid():raise ValueError('outline')
 return w
def surface(outer,holes=[]):
 s=cq.Solid.extrudeLinear(outer,holes,(0,0,-depth))
 assert s.isValid() and s.Volume()>0
 return s
def waves():
 # Offset each of the site's two cubic Beziers along its exact normal.
 cx,cy,w=emblem;u=w/352.;r=12*u
 def curve(b,y,side):
  s=np.linspace(0,1,33)[:,None]
  knots=np.array(b,dtype=float)
  xy=(1-s)**3*knots[0]+3*s*(1-s)**2*knots[1]+3*(1-s)*s*s*knots[2]+s**3*knots[3]
  d=3*((1-s)**2*(knots[1]-knots[0])+2*s*(1-s)*(knots[2]-knots[1])+s**2*(knots[3]-knots[2]))
  n=d[:,::-1]*[-1.,1.];n/=np.linalg.norm(n,axis=1)[:,None]
  p=xy*u+[cx,y]+n*side*r
  return cq.Edge.makeSpline([vec(q)for q in p],tangents=(cq.Vector(1,0,0),cq.Vector(1,0,0)))
 for i in range(4):
  y=cy+(69-i*66)*u
  c=[[(-164,0),(-106,0),(-66,60),(0,60)],[(0,60),(66,60),(106,0),(164,0)]]
  edges=[curve(b,y,side)for side in [1,-1]for b in c]
  for side in [-1,1]:
   x=cx+164*side*u
   edges.append(cq.Edge.makeThreePointArc(vec((x,y-r)),vec((x+side*r,y)),vec((x,y+r))))
  yield surface(wire(edges))
class Letter(BasePen):
 def __init__(self,s):super().__init__(s);self.paths=[]
 def _moveTo(self,p):self.edges=[];self.last=self.first=p
 def _lineTo(self,p):
  if self.last!=p:self.edges.append([self.last,p])
  self.last=p
 def _qCurveToOne(self,p,q):self.edges.append([self.last,p,q]);self.last=q
 def _curveToOne(self,p,q,r):self.edges.append([self.last,p,q,r]);self.last=r
 def _closePath(self):self._lineTo(self.first);self.paths.append(self.edges)
def flatten(edges):
 p=[]
 for edge in edges:
  b=np.array(edge);n=len(edge)-1;t=np.linspace(0,1,14 if n>1 else 1,endpoint=False)[:,None]
  p.extend(sum(math.comb(n,i)*(1-t)**(n-i)*t**i*b[i]for i in range(n+1)))
 return np.array(p)
def letters():
 cx,cy,W=domain
 font=instantiateVariableFont(TTFont('dmsans.ttf'),{'wght':690})
 glyphs=font.getGlyphSet();cmap=font.getBestCmap();scale=1.
 x=0;chars=[];bounds=[]
 for c in site:
  g=cmap[ord(c)];pen=Letter(glyphs);glyphs[g].draw(pen)
  pts=np.vstack([flatten(e)for e in pen.paths]);l,b=pts.min(0);r,t=pts.max(0)
  if bounds:x=max(x,bounds[-1][2]+68.-l)
  chars.append((c,x,pen.paths));bounds.append([l+x,b,r+x,t])
  x+=glyphs[g].width-28.
 lo=np.min(bounds,axis=0);hi=np.max(bounds,axis=0)
 scale=W/(hi[2]-lo[0]);offset=np.array([cx,cy])-scale*np.array([(hi[2]+lo[0])/2,(hi[3]+lo[1])/2])
 for i,(c,x,paths)in enumerate(chars):
  offset0=offset+[scale*x,0]
  cont=[]
  # The font draws the e crossbar over its stem. Split exactly at their intersections.
  if c=='e':
   from scipy.optimize import brentq
   def trim(h,y):
    a,b,d=np.array(h);t=brentq(lambda v:((1-v)**2*a+2*v*(1-v)*b+v*v*d)[1]-y,0.,1.)
    u=a+t*(b-a);v=b+t*(d-b);k=u+t*(v-u)
    return [[a,u,k],[k,v,d]]
   h=paths[0]
   end=trim(h[18],h[13][0][1])[0]
   start=trim(h[20],h[11][0][1])[1]
   paths=[h[:11]+[[h[11][0],start[0]],start]+h[21:],[[end[-1],h[13][-1]]]+h[14:18]+[end]]
  for path in paths:
   poly=Polygon(flatten(path)*scale+offset0)
   if not poly.is_valid:
    from shapely.validation import explain_validity
    print(i,c,explain_validity(poly),path[:3],path[-2:]);raise ValueError()
   e=[]
   for edge in path:
    pts=[vec(v*scale+offset0) for v in np.array(edge)]
    e.append(cq.Edge.makeLine(*pts) if len(pts)==2 else cq.Edge.makeBezier(pts))
   cont.append((poly,wire(e)))
  for j,(p,w) in enumerate(cont):
   if any(other.contains(p) for k,(other,_)in enumerate(cont)if j!=k):continue
   yield i,c,p,surface(w,[ww for q,ww in cont if q is not p and p.contains(q)])
def bounds(s):
 b=s.BoundingBox()
 return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],5).tolist()
def tess(s):
 a,b=s.tessellate(.007,.09);m=tr.Trimesh([v.toTuple() for v in a],b)
 m.merge_vertices(digits_vertex=6);m.remove_unreferenced_vertices()
 assert m.is_volume
 return m
def run():
 a=list(waves());cc=list(letters());b=[q[-1] for q in cc]
 print('Letters',len(b),''.join(dict((i,c) for i,c,_,_ in cc).values()),'min gap',min(round(z[2].distance(zz[2]),3)for z,zz in combinations(cc,2)),flush=True)
 ass=cq.Assembly(name='50C Nonplanar inlay profiles')
 for m,n,link,col in [(a,2,'Red waves','ed1c24'),(b,3,'White domain','fafbfc')]:
  ss=cq.Compound.makeCompound(m)
  print(link,len(m),ss.isValid(),ss.Volume(),bounds(ss),flush=True)
  ss.exportBrep(f'ink{n}.brep')
  for i,s in enumerate(m,1):ass.add(s,name=('Wave '+str(i) if n==2 else 'Letter %02d - '%i+cc[i-1][1].replace('.','dot')),color=cq.Color(*[v/255 for v in bytes.fromhex(col)]))
  t=tess(ss)
  t.export(f'ink{n}.stl')
  print('mesh',len(t.faces),t.volume,flush=True)
 path=out/'50C Nonplanar inlay profiles.step'
 ass.export(str(path))
 parts=cq.importers.importStep(str(path)).solids().vals()
 print('STEP',len(parts),'valid',all(x.isValid() for x in parts),flush=True)
 assert len(parts)==len(a)+len(b)
if __name__=='__main__':run()
