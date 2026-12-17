from prepare import *
# Use the same installed plane transformed to the print orientation for the two assembly views.
for i in [2,3]:local(tr.load('baseline%d.stl'%i)).export('prior%d.stl'%i)
for i in [1,2,3,4]:
 tr.load(out/(names[i-1]+'.stl')).export('new%d.stl'%i)
for key,pts in [('old',middle),('new',front+rear)]:
 cylinders=[]
 for x,y in pts:
  ins=cq.Solid.makeCylinder(2.49,4,(-195-x,y-195,5)).cut(cq.Solid.makeCylinder(1.24,5,(-195-x,y-195,4.9)))
  cylinders.append(ins)
 cq.Compound.makeCompound(cylinders).exportStl('brass'+key+'.stl',tolerance=.01,angularTolerance=.11,relative=False)
