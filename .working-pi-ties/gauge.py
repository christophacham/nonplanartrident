from design import *
import shapely as sh, re,math
from shapely import Polygon
import json,zipfile
def inspect(src,part):
 sample=part=='test'
 ori=tr.transformations.euler_matrix(np.deg2rad(-90),0,np.deg2rad(42.5))[:3,:3]
 m=tr.load('coupon.stl') if sample else tr.util.concatenate([tr.load('black.stl'),tr.load('fineaccent.stl')])
 m.apply_transform(np.vstack([np.column_stack([ori,[0,0,0]]),[0.,0.,0.,1.]]))
 center=m.bounds.mean(axis=0)
 def convert(X,Y):return ((np.stack([X,Y],axis=-1)-[170,160]+center[:2])@ori[:2,[0,2]])
 def profile(l,r):
  a=np.linspace(0,np.pi/2,61)
  def edge(t):
   R=3.4+t
   return [(l-t,z+.2)]+[(l+3.4-R*np.cos(u),z-.05-R*np.sin(u)) for u in a]+[(r-3.4+R*np.sin(u),z-.05-R*np.cos(u)) for u in a]+[(r+t,z+.2)]
  return Polygon(edge(.7)+edge(-.7)[::-1])
 expr=re.compile(r'([XYEIJ])(-?[.0-9]+)')
 val=[[],[]];X=Y=0.;Z=0;w=.4;feature=''
 for line in open(src):
  if line.startswith('; Z_HEIGHT: '):
   Z=float(line.split()[-1])
   if Z>14.6:break
  if line.startswith('; FEATURE: '):feature=line[11:].strip()
  if line.startswith('; LINE_WIDTH: '):w=float(line.split()[-1])
  if Z<2.4 or not line.startswith(('G0 ','G1 ','G2 ','G3 ')): continue
  d={k:float(v) for k,v in expr.findall(line)}
  x,y=d.get('X',X),d.get('Y',Y)
  if d.get('E',0)>0 and (X!=x or Y!=y) and feature not in ('Prime tower','Flush','Custom'):
   for i,(_,_,a) in enumerate(sites):
    if abs((10-Z+.1)-a)>=1.9:continue
    ps=[(X,Y),(x,y)]
    if 'I' in d and 'J' in d:
     ox=X+d['I'];oy=Y+d['J'];A=np.arctan2(Y-oy,X-ox);B=np.arctan2(y-oy,x-ox);R=np.hypot(X-ox,Y-oy);sg=1 if line.startswith('G3') else -1
     da=((B-A)*sg)%(2*np.pi)*sg
     th=np.linspace(A,A+da,max(4,int(R*abs(da)/.1)+1))
     ps=list(zip(ox+R*np.cos(th),oy+R*np.sin(th)))
    for p,q in zip(ps,ps[1:]):val[i].append((p,q,Z,w))
  X=x;Y=y
 for i,records in enumerate(val):
  p=profile(*sites[i][:2])
  A=np.array([[k[0],k[1]] for k in records])
  points=convert(A[:,:,0],A[:,:,1]);mask=sh.intersects(sh.linestrings(points),sh.box(-137,-582,-95,-573))
  core=sh.linestrings(points[mask]);w=np.array([k[3] for k in records])[mask];zs=np.array([k[2] for k in records])[mask]
  d=sh.distance(p,core)-w/2;print(src,i,'layers',len(set(zs)),'min gap',d.min(),'width',w[d.argmin()],'paths',len(d),flush=True)
  assert len(set(zs))>=18 and d.min()>0
if __name__=='__main__':inspect(sys.argv[1],sys.argv[2])
