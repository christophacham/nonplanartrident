from m3 import *
def structure(g,r,top=-12.65,bottom=-29.25):
 # Hexagon below the magnet, with two small integral triangular cells for the guide bearings.
 w=13.25
 c=4.8
 h=top
 v=cq.Workplane('YZ',origin=(-64 if r else -37.6,0,0)).polyline([(-w,bottom),(w,bottom),(w,h-w+c),(c,h),(-c,h),(-w,h-w+c)]).close().extrude(130).edges('|X').fillet(1.2).val()
 g=one(g.cut(v))
 for s in [-1,1]:
  pts=[(y*s,z) for y,z in [(8.3,-11.2),(10.4,-8.3),(12.95,-7.25),(12.95,-16.2)]]
  cavity=cq.Workplane('YZ',origin=(-34.5,0,0)).polyline(pts).close().extrude(73.7).edges('|X').fillet(.63).val()
  g=one(g.cut(cavity))
 return g
def folds(g,r):
 # Branch rows anchored directly in the beam floor above the large arch. Use smaller pitch at the carriage.
 if r:
  c=[rib((-95.,-14.),(-85.,-21.),.94),rib((-68.,6.),(-64.,10.),.9,-11,6),
     rib((-57.,-5.),(-48.,5.),1.0,-10.8,6)]
 else:c=[rib((-63.0,6.1),(-53.0,8.),.88)]
 return one(g.cut(*c))
def web(g,x):
 p=cq.Workplane('YZ',origin=(x,0,0)).rect(27.2,18.9).extrude(1.8).val().translate((0,0,-21.0))
 w=cq.Workplane('YZ',origin=(x-1,0,0)).polyline([(-9,-27.),(9,-27.),(9,-23),(2.5,-16.5),(-2.5,-16.5),(-9,-23)]).close().extrude(4).edges('|X').fillet(1.8).val()
 return one(g.fuse(p.cut(w)))
def model(name,r):
 g=nut(cq.Shape.importBrep('../y'+str(2*r)+'.brep'),r)
 g=structure(g,r)
 g=crest(g,r)
 g=folds(g,r)
 if name=='J':g=web(g,25.4)
 return g
if __name__=='__main__':produce(model,sys.argv[1:])
