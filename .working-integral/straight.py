from skin import *
# X width specified on plane normal to the turning stream, Y extends fore and aft.
options={
'E':(19.4,13.15,3.45,16,-6.6,-5.95,-5.1,46,0),
'F':(19.85,13.9,3.00,17,-5.6,-5.1,-4.8,48,0),
'G':(19.8,13.1,3.00,17,2.85,2.1,1.4,54,0),
'H':(19.9,13.4,3.15,17,-7.6,-6.93,-5.74,58,0),
'J':(19.4,13.75,3.15,17,-4.15,-4.2,-4.32,54,0),
'K':(19.6,13.55,3.05,15.4,1.0,.8,.5,48,0),
'L':(19.4,13.00,3.4,16,-9.0,-7.42,-5.2,52,0),
'M':(19.65,13.2,3.5,16,-6.4,-5.80,-4.90,50,1)}
def prof(k,t=0):
 x,z,w,b,y,yy,y3,tilt,guide=options[k]
 return [(x,y,z,w+2*t,b+2*t,.52+.53*t,tilt),
 (x+3.22,yy,z+2.51,w+1.0+2*t,b+1.36+2*t,.73+.46*t,tilt-8),
 (25.20,y3,19.93,6.78+2*t,20.45+2*t,1.45+.52*t,22),
 (26.05,-3.84,25.62,8.36+2*t,22.2+2*t,2.0+.53*t,8),
 (26.78,-2.99,32,9.27+2*t,21.65+2*t,2.2+.53*t,0),
 (28.22,-.32,45,10.25+2*t,19.5+2*t,2.6+.51*t,0),
 (29.76,2.33,58,10.35+2*t,16.2+2*t,2.50+.5*t,0),
 (31.29,5.14,71,9.8+2*t,13.65+2*t,2.45+.52*t,0),
 (32.27,7.04,81,9.8+2*t,11.22+2*t,2.15+.53*t,0),
 (32.32,7.30,90,9.9+2*t,10.8+2*t,2.12+.54*t,0),
 (32.1,7.25,97,9.8+2*t,9.95+2*t,2.0+.5*t,0),
 (32.1,7.25,102,9.8+2*t,9.95+2*t,2.0+.5*t,0)]
def top(t=0):
 # fork guide, exit at z=101 with a male tongue down to 97.
 return [(32.1,7.25,97.1,9.80+2*t,9.95+2*t,2+.5*t,0),(32.1,7.25,102,9.8+2*t,9.95+2*t,2+.5*t,0),
 (31.6,8.0,117,10.9+2*t,10.93+2*t,2.4+.5*t,-4),(28.65,11.2,131.2,11+2*t,11.35+2*t,2.7+.5*t,-18),(23,15.35,140.2,11+2*t,11.3+2*t,2.7+.5*t,-38),(15.0,17.55,145.9,11+2*t,11.3+2*t,2.7+.5*t,-57),(7,18,150.2,11.3+2*t,11.5+2*t,2.7+.5*t,-59),(1,18,153.7,11.3+2*t,11.5+2*t,2.7+.5*t,-54)]
def upper9():
 a=octs(top())
 return trunk(9.55,149,35).fuse(a,a.mirror('YZ'),tol=1.e-5)
def duct(k):
 a=octs(prof(k))
 if options[k][-1]:
  rings=[]
  for x,y,z,w,b,h,v in prof(k)[:5]:
   q=np.array([x,y,z])
   d0=(w/2+1.2)*np.array([cos(radians(v)),0,-sin(radians(v))]);dy=np.array([0,.57,0])
   rings.append([q-d0-dy,q+d0-dy,q+d0+dy,q-d0+dy])
  a=a.cut(loft([np.array(rings[0])+[-1,0,-.65]]+rings))
 return a
def export(g,n):
 print(n,g.isValid(),len(g.Solids()),flush=True)
 assert len(g.Solids())==1 and g.isValid()
 g.exportStl(str(home/'cfd'/(n+'.stl')),tolerance=.02,angularTolerance=.09,relative=False)
 save(g,home/('pass'+n))
if __name__=='__main__':
 for k in sys.argv[1:]:
  if k=='upper9':export(upper9(),k);continue
  export(duct(k),k)
  export(octs(prof(k,1.28)[:5]),'out'+k)
