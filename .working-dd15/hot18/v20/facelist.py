from crop import *
for f in old.Faces():
 b=box(f)
 if b[0]<-10 and b[1]>-20 and b[2]<-29 and b[5]>27 and b[4]<44:print(f.geomType(),b.round(4))
