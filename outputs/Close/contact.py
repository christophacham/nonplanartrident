from simple import *
import itertools
# Check solid contact on exact CAD from each printed arm. Include ball, magnet, and both rods at assembly.
for i in range(3):
 g=cq.importers.importStep(f'Parts/A{i}.step').val()
 rods=[along(-23,87,y,ZROD,1.5) for y in (-HALF,HALF)]
 print(i,'rod clearances to magnet',rods[0].distance(bar()),'mirror',rods[1].distance(bar()))
 for x in [-11.39,0.,12.,28.]:
  b=cq.Solid.makeSphere(6.,(x,0,0),angleDegrees1=-90)
  D=[b.distance(j) for j in [g,bar(),*rods]]
  print(i,x,'body magnet rod rod',np.round(D,5),flush=True)
  assert D[0]>.5 and abs(D[1]-.25)<1e-5 and max(D[2:])<1.e-5
 assert g.intersect(bar()).Volume()<.001
 print('end cap',endcap().distance(bar()))
 assert g.intersect(endcap()).Volume()<.001
for delta,seat,lip in [(0,0,0),(.1,.05,.05),(.2,.05,.05),(.2,.1,.1)]:
 z=sqrt(7.5**2-(HALF+delta/2)**2)
 print('extra total pitch', delta,'seat low',seat,'magnet high',lip,'gap',GAP+ZROD+z-seat-lip)
