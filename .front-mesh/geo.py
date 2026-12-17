import cadquery as q,numpy as np
s=q.Shape.importBrep("../.working-pi-ties/new.brep")
def b(s):
 m=s.BoundingBox();return np.round([m.xmin,m.ymin,m.zmin,m.xmax,m.ymax,m.zmax],3)
if __name__=="__main__":
 print(s.isValid(),len(s.Solids()),s.Volume(),b(s))
 for f in sorted(s.Faces(),key=lambda f:-f.Area()):
  if f.Area()<80:break
  if b(f)[3]<0: continue
  print(f.geomType(),round(f.Area(),1),b(f),len(f.innerWires()))
