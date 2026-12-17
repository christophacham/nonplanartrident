from seatdesign import *
from shapely.geometry import Polygon,Point
def clip(x,s,y,way,t=0,label=''):
 # 5mm thick spine, smooth cheeks to avoid covering the fan aperture
 gap=20.8+t
 z=-551.9218
 path=[(-4.5,29),(4.5,29),(4.5,-29),(-4.5,-29)]
 def slab(a,b,h,H,d,D):return box(*sorted([x+s*d,x+s*D]),y+a,y+b,z+h,z+H)
 k=slab(-4.5,4.5,-29,29,gap,gap+5)
 adds=[];cuts=[]
 for j in [-1,1]:
  adds+=[cyl(x,y,z+j*19,s,4.3,.95,gap+1)]
  cuts+=[cyl(x,y,z+j*19,s,1.75,-1,gap+6)]
  for w in ([-1,1] if way==0 else [way]):
   # 3.8mm pins into the original 4.5mm fan holes
   p=[(3.5,19),(5.3,21),(14.7,21),(16.5,22.8),(16.5,27.2),(14.7,29),(3.5,29)]
   wire=c.Wire.makePolygon([(x+s*gap,y+w*a,z+j*b) for a,b in p],close=True)
   adds+=[c.Solid.extrudeLinear(wire,[],(5*s,0,0)),cyl(x,y+12.5*w,z+25*j,s,1.9,gap-1.7,gap+.5)]
 k=k.fuse(*adds).clean().cut(*cuts).clean()
 if label: export(k,label)
 return k
def config(i):
 s=1 if i==2 else -1
 x=-380 if i==2 else -10.000599709
 y0=195 if i==2 else 195.375
 return x,s,y0,i-2
def work(i):
 x,s,y0,t=config(i)
 for j in [-1,0,1]:clip(x,s,y0+j*75,-j,t,'clamp%d%d'%(i,j+1))
def fab():
 for i in [2,3]:work(i)
if __name__=='__main__':fab()
