from openrear import *
u=loadb('openrear')
for k,f in sorted(enumerate(u.Faces()), key=lambda a:-a[1].Area()):
 if f.Area()<120 and abs(f.Area()-2308.973)>.02:continue
 print(k,f.geomType(),round(f.Area(),2),np.round(bb(f),2),np.round(f.normalAt().toTuple(),3))
