from refine import *
from contact import test,cmake
from mounts import sectionPad
def rim(z,x0,x1,y0,y1,front,back,cb=1.5):
 return np.array([(x0+cb,y0,z),(x1-front*.75,y0,z),(x1,y0+front,z),(x1,y1-back,z),(x1-back,y1,z),(x0+cb,y1,z),(x0,y1-cb,z),(x0,y0+cb,z)])
def sk(k):
 # small shell grows from the outlet. The rear surface is coplanar for printing.
 p=prof(k,1.65)[:3]
 r=[poly(*s) for s in p]
 r.extend([rim(*row) for row in [
 (24.65,19.37,32.7,-20.5,11.96,3.2,2.25),
 (30,18,33.85,-25.7,14.45,3.6,2.55),
 (37,17.42,35.25,-28.03,14.61,5.5,2.75),
 (49,17.36,36.27,-27.97,14.67,6.0,3.15),
 (59,17.40,37.16,-27.37,14.6,6.25,3.42),
 (65,17.74,37.68,-24.4,14.57,6.70,3.62),
 (69,19.3,38.02,-18.4,14.48,6.3,3.4),
 (72,22.5,38.38,-10.0,14.47,5.5,3.35),
 (74.6,25.88,38.58,-5.5,14.45,4.05,3.1),
 (78,26.06,38.89,-1.32,14.44,3.55,2.95),
 (81,25.87,39.02,.26,14.44,3.05,2.8),
 (86.8,25.81,39.12,.32,14.46,2.9,2.65),
 (92.8,25.83,39.28,.28,14.46,2.94,2.62),
 (97,24.79,39.38,.01,14.55,3.1,2.8),
 (101,24.72,39.48,-.08,14.58,3.22,2.87)]])
 # Planar rear print datum, no suspended back wall.
 for i,r0 in enumerate(r):
  if i>=4:
   r0[4:6,1]=14.72
   r0[3,1]+=0.10;r0[6,1]+=0.10
 return loft(r)
def trim(g):return g.intersect(box((-48,-34,5),(48,14.555,175)))
def bod(k,verbose=False):
 # stations and pads
 g=trim(sk(k))
 if verbose:print('skin',g.Volume(),g.isValid(),flush=True)
 lo,up=sectionPad(1)
 # thin vertical back stay. Tapers into the shoulders to spread screw load
 stay=box((15.20,9.20,19.9),(22.7,14.582,69.9),1.55,'|Y')
 inner=box((18.2,1.2,22.0),(24.5,14.525,68.1),1.4,'|Y')
 brace=lo.fuse(up,stay,inner).clean()
 if verbose:print('brace',brace.Volume(),len(brace.Solids()),brace.isValid(),flush=True)
 g=g.fuse(brace,tol=1e-5).clean()
 if verbose:print('after',g.Volume(),len(g.Solids()),g.isValid(),flush=True)
 g=g.cut(cyl((16.135,-24,19.445),Y,1.76,44),cyl((16.135,-12,71.05748),Y,1.76,40),cyl((16.135,-31,71.05748),Y,3.06,33.5968),tol=.00001)
 g=g.cut(box((11,14.56,15),(40,30,100)))
 if verbose:print('drills',g.Volume(),len(g.Solids()),g.isValid(),flush=True)
 return g
def airway(k):
 # extend lower planes to cut through the skin
 p=prof(k)
 pp=[poly(*i) for i in p]
 pp.insert(0,pp[0]-[1.5,0,1.1])
 return loft(pp)
def socket(start,end,t):
 return octs([(32.1,7.25,z,11.9+t,11.95+t,2.6+.15*t,0) for z in [start,end]])
def build(k,verbose=False):
 g=bod(k,verbose)
 if verbose:save(g,home/('rough'+k))
 h=airway(k)
 if verbose:print('water',h.isValid(),flush=True)
 g=g.cut(h,tol=.00001)
 if verbose:print('flow cut',g.Volume(),len(g.Solids()),len(g.Shells()),g.isValid(),flush=True)
 g=g.cut(socket(96.95,102,.40)).clean()
 print('final',g.Volume(),len(g.Solids()),len(g.Shells()),g.isValid(),flush=True)
 return g
if __name__=='__main__':
 for k in sys.argv[1:]:
  g=build(k,True)
  save(g,home/('shell'+k));m=mesh(g);print(m.is_volume,m.bounds,flush=True)
  m.export(home/('shell'+k+'.stl'))
  mm=cmake()
  for s in [1,-1]:test(mirror(g,s),mm,1)
