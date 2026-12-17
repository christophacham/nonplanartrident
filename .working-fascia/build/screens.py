from wingplates import *
import math
pitch=6.25
def screen(side):
 L=302 if side else 62.5
 holes=[];pins=[]
 if side:pins=[(j,h) for j in (-125,-75,0,75,125) for h in ([-19] if abs(j)==125 else [-19,19])]
 counts=0
 for j in range(10):
  v=(j-4.5)*pitch*math.sqrt(3)/2
  for k in range(-25,26):
   u=(k+.5*(j%2))*pitch
   if abs(u)>L/2-4.0 or any((u-a)**2+(v-b)**2<7.75**2 for a,b in pins):continue
   r=2.75;h=r/math.sqrt(3)
   holes.append(c.Wire.makePolygon([(u+a,v+b,0) for a,b in [(0,2*h),(-r,h),(-r,-h),(0,-2*h),(r,-h),(r,h)]],close=True))
   counts+=1
 for u,v in pins:holes.append(c.Wire.makeCircle(1.85,(u,v,0),(0,0,1)))
 outer=c.Wire.makePolygon([(x,y,0) for x,y in [(-L/2,-30),(L/2,-30),(L/2,30),(-L/2,30)]],close=True)
 print('vent count',counts,'free field',(5.5/pitch)**2,flush=True)
 return c.Solid.extrudeLinear(outer,holes,(0,0,.8))
def orientScreen(o,idx):
 if idx<4:
  x,s,y,d=config(idx)
  return o.rotate((0,0,0),(1,1,1),120).translate((x if s==1 else x-.8,y,-551.9218))
 return o.rotate((0,0,0),(1,0,0),90).translate((-195+(-52.9 if idx==4 else 52.9),379.8,-551.3))
if __name__=='__main__':
 for p in (False,True):
  m=screen(p)
  export(m,'hexsheet'+str(int(p)))
  for i in ([2,3] if p else [4,5]):
   t=orientScreen(m,i);t.exportStl('screena%d.stl'%i,tolerance=.02,angularTolerance=.15,relative=False)
   print(i,bb(t),flush=True)
