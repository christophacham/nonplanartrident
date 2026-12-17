from target import *
d=pt/np.linalg.norm(pt)
# short section of the lead where it leaves the board
p=O+pt+10*d
for side in [-1,1]:
 pts=[p,p+d*.9,p+np.array([side,-1.3,1.1]),p+np.array([3.8*side,-1.4,1.9]),O+[6.5*side,-25.2,19.0],O+[8.5*side,-23.5,20],O+[9.5*side,-19.5,21],O+[10*side,-16,22]]
 for a,b in zip(pts,pts[1:]):
  q=tm.creation.cylinder(radius=.95,segment=[a,b]);print(a.round(2),round(check(q)[0],2),check(q)[1])
