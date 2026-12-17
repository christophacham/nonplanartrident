from section import *
from meascut import sections
import manifold3d as mf
def stock(n):return rd('stock'+str(n))
def alt(n):return rd('../v15hw'+str(n))
def limits(p):
 vs=p.vertices
 return np.r_[vs.min(axis=0),vs.max(axis=0)].round(2)
def tr(g,x=0,y=0,z=0,r=0,flip=False):
 if flip:g=g.rotate((0,0,0),(1,0,0),180)
 if r:g=g.rotate((0,0,0),(0,0,1),r)
 return g.translate((x,y,z))
def mm(g,tol=.012,a=.14):
 vs,fs=g.tessellate(tol,a);p=tm.Trimesh([v.toTuple() for v in vs],fs)
 if p.volume<0:p.invert()
 return p
def outg(n,g,also=True):
 g.exportBrep(n+'.brep');print(n,box(g).round(2),g.Volume(),g.isValid(),flush=True)
 if also:
  m=mm(g);m.export(n+'.stl')
def hotD():
 # Flip the manufacturer's Z axis. Trim the V6 groove collar at the four-hole face.
 for i in range(13):
  if i in (6,7):continue
  g=rd(f'D{i}')
  if i==9:
   g=g.intersect(cq.Solid.makeBox(80,80,60,(-40,-40,38.05)),tol=.000005).clean().Solids()[0]
  g=tr(g.translate((6.48857,-.014882,-83.55)),r=-90,flip=True)
  outg('dh'+str(i),g)
def hotR():
 for i in ['shell0','shell1',*range(30)]:
  if i in (0,1,2,5,7,11,12,13,15,22,23,24,25,27,28,29):continue
  g=tr(rd(f'R{i}'),z=21,r=-75)
  outg('rh'+str(i),g)
def hotC():
 for i in range(14):
  g=tr(rd('C'+str(i)),z=47.2,r=180)
  outg('ch'+str(i),g)
if __name__=='__main__':
 for k in sys.argv[1:]:globals()['hot'+k]()
