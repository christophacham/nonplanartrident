from inspection import *
from shapely.geometry import Polygon
from shapely.affinity import rotate
R=[g for n,g,c in solidset('receiver')];C=[g for n,g,c in solidset('cart')]
for i in [35,36,37,38,39,40,45]:
 print(i,bounds(C[i]))
z0=74.5
S=cq.Solid.makeCylinder(.875,31,(0,0,74.5),(0,0,1))
for i in [36,39,43,37,40]:print('strand to',i,C[i].distance(S),C[i].intersect(S).Volume())
for i,j in [(35,45),(35,36),(35,37),(35,43),(36,39),(37,40),(38,39),(38,40)]:print(i,j,C[i].distance(C[j]),C[i].intersect(C[j]).Volume())
def gear(j):
 g=C[j]
 f=max([f for f in g.Faces() if f.geomType()=='PLANE'],key=lambda t:t.Area())
 w=f.outerWire()
 print('profile',len(w.Vertices()),bounds(w))
 v=np.array([i.toTuple() for i in w.Vertices()])
 q=np.arctan2(v[:,2]-87,v[:,0]-(-5 if j==37 else 5))
 p=Polygon(v[q.argsort()][:,[0,2]])
 assert p.is_valid
 return p
a=gear(37);b=gear(40)
rows=[]
for d in np.linspace(0,22.5,451):
 x=rotate(a,d,origin=(-5,87));y=rotate(b,-d,origin=(5,87))
 rows.append([d,x.distance(y),x.intersection(y).area])
print('min dist',min(rows,key=lambda r:r[1]),'max int area',max(rows,key=lambda r:r[2]),'min int', min(rows,key=lambda r:r[2]))
t=max(rows,key=lambda r:r[2])[0]
print('angle',t)
u=C[37].rotate((-5,0,87),(-5,-1,87),t)
v=C[40].rotate((5,0,87),(5,1,87),t)
print('exact angle values',u.distance(v),u.intersect(v).Volume())
for k in [8.72,8.9]:
 ang=math.degrees(math.pi/6-math.acos(k/8.55*math.cos(math.pi/6)))
 print(k,ang,'full linear',2*math.radians(ang)*4.115)
print('rad',(4.115*math.pi/180))
np.savetxt(dest/'16T rotation sweep.csv',rows,fmt='%.8f',delimiter=',',comments='',header='Relative drive motion deg,Gap outside teeth mm,Interference area mm2')
