"""Trident servo dock, standalone concept. Millimetres in original frame coordinates."""
from reference import *
base=Path(__file__).resolve().parent
dest=base.parent/'outputs/R2 250/V14 inside clips' if base.name=='.working-clip14' else base.parent
ax=31.9;ay=10.0
ink='283644';red2='EF3539';accent='14B9AA';ribbon='20D2BC'
@lru_cache(None)
def shell():
 spine=cham(box((0,-9.35,78.8),(7.35,9.35,153.0),3.0,'|X'),.58,'>X')
 rib=fil(xz([(5.7,87.15),(11.2,90),(26.8,90),(26.8,94.8),(22.75,98.7),(9.7,98.7),(5.7,103.0)],-.50,10.),1.,'|Y')
 plate=fil(xz([(5.3,91),(21,91),(25.48,96),(25.48,135.4),(21.1,140.45),(11.4,140.45),(5.3,143.3)],5,5.8),1.5,'|Y')
 post=box((22.7,-.5,90),(25.48,21,143.6),.77)
 seat=cham(box((22.7,-.5,90),(36.25,21.,94.8),1.85),.36,'not |Z')
 seat=seat.fuse(cyl((ax,ay,94.6),Z,3.40,1.85))
 # U shaped bearing with a removable outer cheek. Slider loads from +X.
 head=cham(box((22.7,-.5,125.6),(35.25,21.,143.6),1.6),.54,'not |Z')
 slot=box((ax-3.18,ay-4.2,124),(38,ay+4.2,145),.66)
 head=head.cut(slot)
 g=spine.fuse(rib,plate,post,seat,head).clean()
 g=g.cut(box((9.02,-1,111.50),(22.08,13,135.30),.63,'|Y'))
 g=g.cut(box((10,1,96.3),(20.6,12,101.7),1.4,'|Y'))
 for h in [84.9,146.4]:
  g=g.cut(cyl((-1,0,h),X,2.73,12),cyl((4.5,0,h),X,5.02,6))
 for h in [109.50,137.30]:g=g.cut(cyl((shaftX,4.6,h),Y,1.07,7.5))
 for y in [2.8,17.6]:g=g.cut(cyl((28.3,y,134.5),X,1.08,9))
 # Captive cable cradle on the back of the mounting flange, parked away from the travel slot.
 carrier=box((1,8.8,150.3),(8.6,21.9,156.8),1.1,'|X')
 carrier=carrier.cut(cyl((0,17.5,154.809),X,2.00,10),box((0,16.02,154.809),(10,18.98,158)))
 g=g.fuse(carrier).clean()
 return g
@lru_cache(None)
def cover():
 g=cham(box((35.25,-.36,125.72),(38.15,20.86,143.48),1.44,'|X'),.40,'>X')
 for y in [2.8,17.6]:g=g.cut(cyl((34,y,134.5),X,1.38,6),cyl((36.72,y,134.5),X,2.38,3))
 for h in [131,134.5,138]:
  g=g.cut(box((37.6,7.08,h-.55),(39,13.32,h+.55),.47,'|X'))
 return g
@lru_cache(None)
def plunger():
 p=[(27.,-4.8),(36.87,-4.8),(37.55,-4.12),(37.55,26.55),(35.3,29.95),(30.65,29.95),(26.32,21.0),(26.32,-4.12)]
 g=cham(fil(xy(p,100.6,9),.62,'|Z'),.28,'not |Z')
 stem=cham(box((ax-3,ay-4,109.12),(ax+3,ay+4,144.6),.82),.52,'>Z')
 g=g.fuse(stem,cyl((ax,ay,98.95),Z,3.40,1.75)).clean().cut(cyl((pinX,pinY,99.9),Z,1.515,7.75))
 return g
def spring(lift):
 r=3.96;rw=.245;h=5.8+lift-2*rw;N=7
 curve=cq.Wire.makeHelix(h/N,h,r)
 profile=cq.Wire.makeCircle(rw,cq.Vector(r,0,0),cq.Vector(0,r,h/(2*pi*N)))
 return cq.Solid.sweep(profile,[],curve,True,True).translate((ax,ay,94.8+rw))
@lru_cache(None)
def slideUnit(lift=13):
 items=[('Spine and keyway',shell(),graph),('Guide cover',cover(),ink)]
 items+=fixed()[1:8]
 for y,id in [(2.8,'Front'),(17.6,'Rear')]:items.append((id+' cover screw',bolt((36.72,y,134.5),X,1.045,8,2.12,1.22,.84),steel))
 for j,(n,g,c) in enumerate(moving()[:3]):
  items.append((n,g.rotate((shaftX,0,shaftZ),(shaftX,-1,shaftZ),deg(lift)),c))
 items += [('Keyed plunger',plunger().translate((0,0,lift)),red2),('Contact pin',moving()[4][1].translate((0,0,lift)),steel),('Return spring',spring(lift),steel)]
 return [(n,g.translate(tuple(offset)),c)for n,g,c in items]
def test(v):
 for i,(n,g,c) in enumerate(v):
  if not g.isValid() or len(g.Solids())!=1:print('Invalid',n,g.isValid(),len(g.Solids()))
  a=bounds(g)
  for j,(m,k,h) in enumerate(v[:i]):
   b=bounds(k)
   if min(a[3:]-b[:3])<.0001 or min(b[3:]-a[:3])<.0001:continue
   z=g.intersect(k).Volume()
   if z>.0001:print('hit',n,m,round(z,4),flush=True)
 print('checked',len(v),flush=True)
if __name__=='__main__':
 for lift in [13,0,6.5]:test(slideUnit(lift))
