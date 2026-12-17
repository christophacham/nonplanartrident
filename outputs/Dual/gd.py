from ref.read import *
def fan():return cq.importers.importStep('../../Dual Part Cooling/GDSTIME GDB1232 - Drawing Reference.step').val()
if __name__=='__main__':
 f=fan()
 print(bounds(f),len(f.Solids()))
 for face in sorted(f.Faces(),key=lambda f:-f.Area()):
  if face.geomType()=='CYLINDER':
   c=BRepAdaptor_Surface(face.wrapped).Cylinder()
   print('r',round(c.Radius(),3),xyz(c.Location()),xyz(c.Axis().Direction()),bounds(face))
  elif face.Area()>30:print(round(face.Area()),face.geomType(),bounds(face))
