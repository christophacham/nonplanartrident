from readbay import *
for n in [504,505]:
 m=c.Shape.importBrep('chassis%d.brep'%n)
 m.exportStl('Rch%d.stl'%n,tolerance=.018,angularTolerance=.12,relative=False)
