from wide import *
def anchored(r):
 # End the pocket roofs 1.75 mm under the upper chord. This ties the webs directly into the five skin layers.
 trim=poly('XZ',[(x,z-1.75) for x,z in roof(r)]+[(49,-35),(-130,-35)],-50,50)
 for s in tree(r):
  b=s.BoundingBox()
  if b.zmin>0:continue
  if b.zmax<0:yield s;continue
  cap=max(s.Faces(),key=lambda q:q.Center().z)
  extended=cq.Solid.extrudeLinear(cap.outerWire(),[],(0,0,6.85)).translate((0,0,-.05))
  yield s.fuse(extended).clean().intersect(trim)
 for sign in [-1,1]:
  if r and sign<0:a,b=(-61.,-18.6),(-10.,-14.75)
  elif r:a,b=(-61.,16.6),(-10.,14.75)
  else:a,b=(-39.35,sign*16.7),(-10.,sign*14.75)
  yield line(a,b,1.4,-29.15,16).intersect(trim)
 # One more web between the four mounting pad screws and the stationary lug.
 if r:yield line((-102.0,-31.6),(-102.,-23.45),1.55,-29.15,16.).intersect(trim)
 else:yield line(tolocal(-64.,-46.),tolocal(-60.,-38.45),1.38,-29.15,16).intersect(trim)
def last(name,r):
 g=widened(r,1.55)
 v=tunnel(r,w=12.05,b=-29.0,h=-12.55,c=4.05)
 for x,t,a,span in [(27.6,2.75,0.,5.1),(17.,2.3,-21.,7.3),(1.,2.2,21.,7.3),(-22.,2.1,-20.,8.5)]:
  v=v.cut(brace(x,t,a,span))
 g=one(g.cut(v,*highcells(r,12.8,8.05)))
 g=openings(g,r,name)
 g=one(g.cut(*anchored(r)))
 return g
if __name__=='__main__':make('I',last)
