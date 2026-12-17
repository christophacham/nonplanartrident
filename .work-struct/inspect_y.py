from cap import *
for k in (0,2):
 d=root4(k)
 for z in (-12,-8,-3,3,8,12):
    g=d.intersect(box(-150,20,-60,60,z,z+.1))
    for t in g.Solids():print(k,z,bounds(t).ravel().round(2),round(t.Volume()/0.1))
 l=next(row for row in common() if row[0].startswith(labels[k]+' MGN9H'))
 n,g,*r=l
 b=moving(g.translate(tuple(-eyes[k])),basis(k).T,np.zeros(3))
 print('rail',bounds(b))
 for f in b.Faces():
    if f.geomType()=='PLANE' and f.Area()>90:print(f.Area(),bounds(f).ravel().round(3))
