from inspectbase import *
a=near()
f=a[9]
for i,k in enumerate(f.Faces()):
 x,X,y,Y,z,Z=bb(k)
 if y<=3.01 and x<196 and X>160 and Y>=-10 and k.Area()>8:
  print(i,k.geomType(),round(k.Area()),*bb(k),np.round(k.normalAt().toTuple(),3))
for i in [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]: print('solid',i,*bb(a[i]))
