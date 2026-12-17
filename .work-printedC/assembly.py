from prod import *
horn=realhorn()
for distance in (0,.05,.2,.65,1.1,1.5,2,3,5,10):
 status=adapter().intersect(horn.translate((0,-distance,0))).Volume()
 print('Insertion',distance,status)
 assert not status>.0001
# Check diametrical clearances and horn seating in the production cavity
h=horn;cc=adapter();gbody=fixtures()
for h in [0,6.5,13]:
 p=poseC(h)
 for j in [12,13,20,22]:
  for k in range(j):
   if k in [0,1,12,13,16,18,19,20]:
    print('fit',h,j,k,round(p[j][1].distance(p[k][1]),3))
