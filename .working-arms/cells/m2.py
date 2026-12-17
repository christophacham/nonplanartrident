from buildcell import *
import sys,math
def slimtunnel(g,r):
 # 2 mm floor and side walls, 2.15 mm under magnet, flared 45-degree roof
 b,h,w,c=-29.,-11.75,13.05,6.6
 v=cq.Workplane('YZ',origin=(-64 if r else -37.6,0,0)).polyline([(-w,b),(w,b),(w,h-w+c),(c,h),(-c,h),(-w,h-w+c)]).close().extrude(130).edges('|X').fillet(1.1).val()
 return one(g.cut(v))
def high(g,rear,peak=11.8):
 dx=27. if rear else 0.
 a=-62.-dx
 b=-44.-dx
 # paired tapered upper chords kept clear of the central T8 opening and the ball
 rr=[]
 for sign in [-1,1]:
  pts=[(a-1,4.),(a,peak-2),(a+3,peak),(b,peak),(-10.,4.9),(-10.,4.)]
  if rear==False and sign<0:
   pts=[(-58.,4.),(-55,peak),(-44,peak),(-10,4.9),(-10.,4.)]
  v=cq.Workplane('XZ',origin=(0,sign*10.1,0)).polyline(pts).close().extrude(-sign*3.1).val()
  rr.append(v)
 return one(g.fuse(*rr))
def newcore(g,r):
 # slanted ribs through pressure zones for top bridge support
 slot=[rib((-94,-15),(-85,-21),.95),rib((-71.5,9),(-68,2),.9)] if r else [rib((-64.,5.6),(-53.,10.4),.93)]
 return one(g.cut(*slot))
def prime(name,k):
 r=k==2
 g=nut(cq.Shape.importBrep('../y'+str(k)+'.brep'),r)
 g=slimtunnel(g,r)
 if name in 'LBV':g=high(g,r)
 if name in 'VLK':g=newcore(g,r)
 return g
if __name__=='__main__':
 for name in sys.argv[1:]:
  for k in [0,1,2]:
   g=prime(name,k) if k!=1 else one(g.mirror('XZ'))
   print(name,k,g.Volume(),g.BoundingBox().zlen,flush=True)
   g.exportBrep(name+str(k)+'.brep')
   g.exportStl(name+str(k)+'.stl',.012,.09,relative=False)
