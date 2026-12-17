from m6 import *
def tunnel(g,r):
 w,b,c,h=13.3,-29.3,4.5,-12.4
 outline=[(-w,b),(w,b),(w,h-w+c),(c,h),(-c,h),(-w,h-w+c)]
 v=cq.Workplane('YZ',origin=(-64 if r else -37.6,0,0)).polyline(outline).close().extrude(130).edges('|X').fillet(1.15).val()
 g=one(g.cut(v))
 for s in [-1,1]:
  pts=[(y*s,z) for y,z in [(7.48,-10.8),(9.26,-8.0),(13.1,-6.9),(13.1,-16.45)]]
  cavity=cq.Workplane('YZ',origin=(-33.,0,0)).polyline(pts).close().extrude(72.2).edges('|X').fillet(.64).val()
  g=one(g.cut(cavity))
 return g
def ramp(g,r):
 forms=[]
 for s in [-1,1]:
  a,b,h=(-96,-63,13.0) if r else (-64 if s>0 else -58,-40,11.6)
  pts=[(a,4.2),(a,6.6),(a+h-6.6,h),(b,h),(-6.5,5.),(-6.5,4.2)]
  forms.append(cq.Workplane('XZ',origin=(0,s*10.2,0)).polyline(pts).close().extrude(-s*(3.35 if r else 3.10)).val())
 return one(g.fuse(*forms))
def finish(name,r):
 g=nut(cq.Shape.importBrep('../y'+str(2*r)+'.brep'),r)
 g=tunnel(g,r)
 g=ramp(g,r)
 g=pocket(g,r)
 g=web(g,26.8)
 g=gusset(g,r,2.4)
 top=cq.Workplane('XZ').polyline([(1.,5.0),(38,-1.65),(38,8),(1,8)]).close().extrude(24,both=True).val()
 bottom=cq.Workplane('XZ').polyline([(32,-32),(49,-15),(50,-15),(50,-36),(32,-36)]).close().extrude(25,both=True).val()
 return one(g.cut(top,bottom))
if __name__=='__main__':produce(finish,sys.argv[1:])
