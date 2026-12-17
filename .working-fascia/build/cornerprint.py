import trimesh as tr, numpy as np
from pathlib import Path
from math import radians,cos,sin
out=Path('../../outputs/R2 250/Curved front')
cyl=lambda x,y,z,Z,r:tr.creation.cylinder(radius=r,height=Z-z,sections=128).apply_translation([x,y,(Z+z)/2])
def box(x,X,y,Y,z,Z):return tr.creation.box([X-x,Y-y,Z-z]).apply_translation([(x+X)/2,(y+Y)/2,(z+Z)/2])
m=tr.load('Left front corner.stl')
m.apply_translation([195,0,0]);m.apply_scale([-1,1,1]);m.update_faces(m.nondegenerate_faces()&m.unique_faces());m.remove_unreferenced_vertices()
cuts=[cyl(168,0,-535,-523,3.16),cyl(168,0,-524,-518,1.72),box(171.8,185.1,2.82,6,-520,-518),box(171.8,185.1,-6,-2.82,-520,-518),box(190,192.18,10.2,37,-520,-518),box(197.82,200,10.2,37,-520,-518)]
v=tr.boolean.difference([m]+cuts)
print(m.volume,v.volume,v.is_volume,v.is_watertight)
for n,s in [('B left',-1),('A right',1)]:
 k=v.copy().apply_scale([s,1,1])
 k.export(n+'-installed.stl')
 k.apply_transform(tr.transformations.rotation_matrix(np.sign(s)*np.pi/2,[0,1,0]))
 k.apply_translation([-k.bounds[:,0].mean(),-k.bounds[:,1].mean(),-k.bounds[0,2]])
 k.export(str(out/(n+' front corner.stl')))
 print(n,k.is_volume,k.extents)
for i,k in enumerate([cyl(168,0,-526,-523,2.75),cyl(168,0,-523,-515,1.5),cyl(195,19,-591,-530,2.45),cyl(168,0,-547,-526.01,1.54),box(158,185,3,10,-519.99,-514),box(158,185,-10,-3,-519.99,-514),box(185,192,10,37,-519.99,-514),box(198,205,10,37,-519.99,-514)]):
 print(i,tr.boolean.intersection([v,k]).volume)
for t in range(-50,51,5):
 theta=radians(t)
 tool=tr.creation.cylinder(radius=1.55,segment=[[168,0,-544],[168-30*cos(theta),30*sin(theta),-544]],sections=44)
 print(t,round(tr.boolean.intersection([v,tool]).volume,3))
