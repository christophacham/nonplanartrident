from reinforce import *
def hub(r,style):
 x,y=nut(r)
 angle=0 if r else -ANG
 # Spokes fit between insert holes and leave an unbroken band outside the nut barrel.
 for j in range(4):
  a=angle+(j+.5)*pi/2
  rad=lambda d:(x+d*cos(a),y+d*sin(a))
  yield line(rad(8.55),rad(12.35),1.60,-29.2,8.55)
 if r:
  slots=[((-99.,-28.),(-86.6,-28.)),((-97.,-23.),(-93.,-11.4)),
         ((-88.,-22.9),(-78.6,-13.9)),((-92.3,11.),(-81.,13.25)),
         ((-76.,12.95),(-69.,7.6)),((-69.25,-7.1),(-69.25,1.5)),
         ((-88.,-16.3),(-92.,-12.)),((-84.1,-22.),(-74.,-21.8)),
         ((-94.5,-6.),(-94.2,5.7))]
  bottom=[((-110.,-25.1),(-102.,-25.)),((-64.,-16.),(-56.,-15.8))]
  upper=[((-111.,-25.),(-99.,-25.)),((-97.,-16.),(-89.,-18.))]
 else:
  slots=[((-72.,1.25),(-66.,8.9)),((-62.,11.85),(-51.,14.)),
         ((-51.,-16.35),(-43.55,-11.35)),((-42.2,-6.8),(-42.2,5.)),
         ((-67.9,3.7),(-68.35,-3.35)),((-54.0,9.3),(-46.,7.)),
         ((-75.2,.2),(-69.,-4.5))]
  bottom=[((-85.,6.6),(-76.7,.9)),((-63.,6.),(-55.,6.95))]
  upper=[((-86.,7.45),(-76.8,1.0)),((-66.,-7.6),(-55.,-15.4))]
 for a,b in slots:yield line(a,b,1.54,-29.15,8.5)
 for a,b in bottom:yield line(a,b,1.6,-29.18,-22.6)
 for a,b in upper:yield line(a,b,1.6,4.4,8.55)
def openings(g,r,style):
 # Paired triangular windows split the upper bridge on the longer rear arm.
 if r:
  tools=[slab([(-63,-7.7),(-46.2,-7.7),(-54.5,7.8)],-11.,17,1.8),
         slab([(-51.0,7.8),(-42.7,-6.8),(-38.,7.8)],-11.,17,1.8)]
  g=one(g.cut(*tools))
 return one(g.cut(line((-31.15,-6.9),(-28.,7.),2.0,-4.5,16)))
def rails(r,style):
 for sign in (-1,1):
  if r and sign==-1:a,b=(-61.,-17.1),(-21.,-14.8)
  elif r:a,b=(-61.,15.55),(-21.,14.85)
  else:a,b=(-39.5,sign*15.75),(-21.,sign*14.85)
  yield line(a,b,1.38,-29.2,3.2)
def beam(g,r,style):
 # Side trusses are carried inside the outer hull. A pair of skewed webs converges toward the load.
 v=tunnel(r,w=12.45,b=-28.9,h=-12.6,c=4.4)
 for x,t,a in [(27.0,2.9,0),(14.4,1.9,-23),(-1.2,1.9,23)]:v=v.cut(brace(x,t,a,6.85))
 g=one(g.cut(v,*highcells(r,12.8,8.05)))
 return g
def structure(name,r):
 g=post_relief(cq.Shape.importBrep(f'blank{2*int(r)}.brep'))
 g=beam(g,r,name)
 g=openings(g,r,name)
 return one(g.cut(*hub(r,name),*rails(r,name)))
if __name__=='__main__':
 for name in sys.argv[1:]:make(name,structure)
