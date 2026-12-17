from close import *
def usb(o):
 # Copy the unobstructed wing and open the screen cheek to the back.
 r=o.cut(box(-190,44,-120,65,-610,-490)).mirror('YZ')
 b=o.cut(box(-190,-44,-120,65,-610,-490))
 u=status('wing',b.fuse(r).clean())
 # open slot with broken inner corners
 profile=[(18,-579.5),(-42.5,-579.5),(-46,-576),(-46,-555),(-33,-542),(18,-542)]
 u=status('mouth',u.cut(across(-79.0,-74.7,profile)).clean())
 # low, smooth landing flush with the existing lower rail
 land=[(-12.8,-581.6),(-5.6,-574.4),(9.1,-574.4),(10,-575.3),(10,-579.6),(2,-581.5)]
 l=across(-137,-96,land)
 u=status('landing',u.fuse(l).clean())
 u=status('fastener',u.cut(drill(-109.5,5.5,-583,-577,3.28)).clean())
 print(len(u.Shells()))
 assert len(u.Solids())==1
 return u
def gen():
 u=usb(loadb('closed'))
 u.exportBrep('openrear.brep')
 ext(u,'openrear')
if __name__=='__main__':gen()
