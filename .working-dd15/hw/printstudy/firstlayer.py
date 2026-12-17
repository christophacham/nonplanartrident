from validate import *
import validate
validate.plateH=46.0
for d in [0,15,29,90,150,180,199,209,210,211,230,270,305,330,331,340]:
 a,b=0.,32.
 for i in range(14):
  m=(a+b)*.5
  if printat(m,d):b=m
  else:a=m
 print(d,round(b,3),printat(b,d))
