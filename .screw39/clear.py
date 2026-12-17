from model import *
from shapely.geometry import Point,LineString
import csv
p=carriage();raw=carriage(True)
p.exportStep(str(here/'loaded.step'))
for n,g,c in bodies()[1][:4]:print(n,bounds(g),g.isValid())
ss=[];m=mesh(p,.008)
for z in np.linspace(98.61,102.59,19):
 cut=m.section([0,0,1],[0,0,z]);ds=sorted(LineString(path[:,:2]).distance(Point(nx,cy)) for path in cut.discrete)
 ss.append((ds[1]-2.5,z))
print('min remaining wall',min(ss))
for r,z in [(3.4,102.605),(1.45,105.62)]:
 t=cyl((nx,cy,z),Z,r,40)
 print('tool d',r*2,'hits',[(n,t.intersect(g).Volume())for n,g,c in sum(bodies(),[]) if n!="contact screw" and  t.intersect(g).Volume()>.00001])
headcap=mesh(cyl((nx,cy,top),Z,2.75,3.0),.01)
cases=[(min(11,x),x,0) for x in np.arange(0,21.01,.25)]+[(0,0,y) for y in np.linspace(0,10.078,80)]
print('min screw head clearance nominal OD envelope',min([(*client.min_distance_single(headcap,transform=T([h-x,-y,h]),return_name=True),h,x,y) for h,x,y in cases]))
for dz in [-.25,0.,5.,11.]:
 a=p.translate(tuple(slide(dz)))
 print('gap guide',dz,a.distance(post()),a.intersect(post()).Volume())
for d in [-.25,0,.1,.5,1,3,4,6,8,11,20.05]:
 screw0=contactScrew().translate((0,0,d))
 if d>=0:print('screw entry',d,screw0.intersect(p).Volume())
