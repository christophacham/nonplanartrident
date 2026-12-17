from shapely.geometry import Polygon,box
import numpy as np,math,json
root=math.sqrt(3)
pitch=6.25
z0=-544.9554
x0=110.64
def hx(x,z,r):
 h=r/root
 return Polygon([(x+a,z+b) for a,b in [(r,h),(0,2*h),(-r,h),(-r,-h),(0,-2*h),(r,-h)]])
def pattern(inset=.82,offset=.76,phase=0.,maxX=142.15,minX=80.35,zt=-527.68,zb=-574.2):
 cells=[]
 for row in [0,1,-1]:
  for ix in range(-2,3):
   x=x0+25*ix+abs(row)*12.5
   z=z0+row*12.5*root
   c=hx(x,z,10.94-inset).intersection(box(minX,zb,maxX,zt))
   if c.area>7:cells.append(c)
 holes=[]
 for j in range(-6,4):
  for k in range(-6,7):
   x=x0+(k+.5*(j%2))*pitch+phase;z=z0+j*pitch*root/2+offset
   u=hx(x,z,2.75)
   for cell in cells:
    h=u.intersection(cell)
    if h.area<4 or min(h.bounds[2]-h.bounds[0],h.bounds[3]-h.bounds[1])<1.35:continue
    h=h.simplify(.16)
    if min(h.exterior.length, h.area)<4:continue
    holes.append(h)
 return holes
if __name__=="__main__":
 for ph in [0,3.125]:
  for dh in [.76,0,1.5,2.71,-.76]:
   H=pattern(offset=dh,phase=ph)
   print(ph,dh,len(H),sum(c.area for c in H),sum(c.area<8 for c in H),min(math.dist(a,b) for c in H for a,b in zip(c.exterior.coords,list(c.exterior.coords)[1:])))
 for h in pattern():print(round(h.area,2),np.round(h.bounds,3))
