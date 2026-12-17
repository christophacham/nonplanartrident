from view import *
for k,g in enumerate([along(-23,0,y,ZROD,1.5) for y in [-6.3,6.3]]+[box(-35.25,0,-5.,5.,-9.25,-6.25)],1):
 g.exportStl('half'+str(k)+'.stl',.01,.08,relative=False)
