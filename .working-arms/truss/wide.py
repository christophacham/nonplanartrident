from design import *
def widened(r,extra=1.55):
 import new
 local=outline(r,extra)
 if r:
  local[-2]=(-88.,-35.1)
  local[-1]=(-124.05,-35.1)
 else:
  local[1]=tolocal(-84.9,-34.95)
  local[2]=(-73.,11.5)
 new.outline=lambda rear,f:local
 g=post_relief(new.blank(r))
 return g
def tree(r):
 # Slots are sealed or carried into the angled upper face. The lower skins meet on both sides of each slot floor.
 x,y=nut(r)
 for j in range(4):
  a=(0 if r else -ANG)+(j+.5)*pi/2
  xy=lambda distance:(x+distance*cos(a),y+distance*sin(a))
  yield line(xy(8.60),xy(12.2),1.5,-29.2,8.6)
 if r:
  slots=[((-100.,-29.4),(-87.,-29.4)),((-96.5,-23.5),(-92.8,-11.4)),
         ((-87.5,-23.5),(-76.6,-12.)),((-93,11.45),(-81.,14.55)),
         ((-76.6,13.6),(-70.,8.4)),((-69.,-8.6),(-69.,3.1)),
         ((-88.6,-16.9),(-92.8,-12.6)),((-83.5,-23.8),(-73.,-23.1)),
         ((-95.3,-6.4),(-95.3,5.8)),((-111.4,-29.),(-111.4,-23.)),
         ((-91.5,-24.8),(-81.,-26.))]
  bottom=[((-109.,-27.),(-102.,-27.)),((-64.,-17.),(-56.,-16.8))]
 else:
  slots=[((-72.,1.25),(-65.7,10.2)),((-62.,12.4),(-51.,15.0)),
         ((-50.2,-16.9),(-43.6,-11.8)),((-42.,-7.1),(-42.,5.5)),
         ((-67.9,3.9),(-68.35,-3.5)),((-54.2,9.6),(-46.,7.4)),
         ((-75.0,.1),(-69.2,-4.0)),(tolocal(-75.2,-46.),tolocal(-75.2,-38.1))]
  bottom=[((-81.8,7.9),(-74.8,2.7)),((-63.,6.),(-55.8,7.45))]
 for a,b in slots:yield line(a,b,1.51,-29.2,8.6)
 for a,b in bottom:yield line(a,b,1.48,-29.15,-22.4)
def keel(r):
 for sign in [-1,1]:
  if r and sign<0:a,b=(-61.,-18.8),(-10.,-14.8)
  elif r:a,b=(-61.,16.6),(-10.,14.8)
  else:a,b=(-39.35,sign*16.7),(-10.,sign*14.8)
  yield line(a,b,1.50,-29.2,3.25)
def stout(name,r):
 g=widened(r)
 if name=='G':g=beam(g,r,name)
 g=openings(g,r,name)
 return one(g.cut(*tree(r),*keel(r)))
if __name__=='__main__':make('G',stout)
