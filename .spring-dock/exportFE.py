from model import *
carriage().exportStep(str(here/'loaded.step'))
post().exportStep(str(here/'post.step'))
ff,mm,a=bodies()
sm=0.
for n,g,c in mm:
 if n=='shuttle':continue
 mass=g.Volume()*(.0086 if c==brass else .00798)
 sm+=mass
 print(n,round(mass,3))
print('total non print',sm)
