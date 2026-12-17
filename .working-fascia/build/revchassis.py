from readbay import *
a=c.importers.importStep('../../outputs/R2 250/10 R2 chassis.step').val().Solids()
for j,v in enumerate(a):
 if 450<=j<=530 or 635<=j<=660 or (v.Center().z<-512 and v.Center().y>300):
  x,X,y,Y,z,Z=bb(v)
  if Y>350 and z<=-515:
   print(j,bb(v),round(v.Volume(),3),flush=True)
   v.exportBrep('chassis'+str(j)+'.brep')
