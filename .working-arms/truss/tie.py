from wide import *
def tree(r):
 def wall(a,b,width):
  z=min(np.interp(x,*np.array(roof(r)).T) for x in [a[0],b[0]])
  return line(a,b,width,-29.18,float(z)-1.67)
 # Slots are sealed or carried into the angled upper face. The lower skins meet on both sides of each slot floor.
 x,y=nut(r)
 for j in range(4):
  a=(0 if r else -ANG)+(j+.5)*pi/2
  xy=lambda distance:(x+distance*cos(a),y+distance*sin(a))
  yield wall(xy(8.60),xy(12.2),1.5)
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
 for a,b in slots:yield wall(a,b,1.51)
 for a,b in bottom:yield line(a,b,1.48,-29.15,-22.4)
def anchored(r):
 yield from tree(r)
 for sign in [-1,1]:
  if r and sign<0:a,b=(-61.,-18.6),(-10.,-14.75)
  elif r:a,b=(-61.,16.6),(-10.,14.75)
  else:a,b=(-39.35,sign*16.7),(-10.,sign*14.75)
  yield line(a,b,1.45,-29.15,5.14)
 # One more web between the four mounting pad screws and the stationary lug.
 if r:yield line((-102.0,-31.6),(-102.,-23.45),1.55,-29.15,9.94)
 else:yield line(tolocal(-64.,-46.),tolocal(-60.,-38.45),1.38,-29.15,9.95)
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
