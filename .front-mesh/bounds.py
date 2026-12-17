from geo import *
for f in s.Faces():
 if f.geomType()=="BSPLINE" and b(f)[0]>75 and b(f)[1]>-65 and f.Area()>90:
  print(b(f),round(f.Area(),2),np.round(f.normalAt().toTuple(),1),len(f.Edges()))
  print(np.round([[v.X,v.Z] for v in f.Vertices()],3).tolist())
