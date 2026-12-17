s=open('plate.py').read().replace("T=tr.transformations",'''from cadquery import Shape,Compound
main=Shape.importBrep("black.brep")
reds=Shape.importBrep("red.brep").Solids()
extra=reds.pop()
assert extra.BoundingBox().ymin < -41 and extra.BoundingBox().ymin>-44
for j,q in enumerate([main.fuse(extra).clean(),Compound.makeCompound(reds)]):
 q.exportStl("opt"+str(j)+".stl",tolerance=.03,angularTolerance=.13)
 m[j]=tr.load("opt"+str(j)+".stl")
T=tr.transformations''')
open('cost.py','w').write(s)
