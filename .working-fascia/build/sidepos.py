from readbay import *
for i in [2,3]:
 s=get(51).Solids()[i]
 def coord(f):
  b=f.BoundingBox()
  return np.array([(b.xmin+b.xmax)/2,(b.ymin+b.ymax)/2,(b.zmin+b.zmax)/2])
 for f in sorted(s.Faces(),key=lambda a:-a.Area()):
  if f.geomType()=='PLANE' and abs(f.normalAt().x)>.999 and (f.Area()>5500 or abs(f.Area()-65.973)<.01 or abs(f.Area()-25.918)<.01):print(i,coord(f),np.round(f.normalAt().toTuple(),2),round(f.Area(),4))
