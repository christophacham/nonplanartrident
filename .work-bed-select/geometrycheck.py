from parts import *
from OCP.BRepAdaptor import BRepAdaptor_Surface as BS
from OCP.GeomAbs import GeomAbs_Cylinder as CY
S=load('s');H=load('h')
for i in (34,35,37,38,40,42,63,64,188,189):
 s=S[i][1]
 print(i,S[i][0].split('/')[-1],s.Volume(),bb(s))
 if i in (188,189):continue
 for f in s.Faces():
  bs=BS(f.wrapped)
  if bs.GetType()!=CY: continue
  a=bs.Cylinder()
  if abs(a.Axis().Direction().X())<.99 or a.Location().Y()<375:continue
  print('cy',a.Radius(),np.round(a.Location().Coord(),2),bb(f)[:,0].round(2))
print('other')
for i,(n,g,c) in enumerate(H):
 if n.split('/')[-1][:2] not in ['V2','T ','01','00','02','03','04','05','06','07','08','09','10','Co','Me','Be','41','Re']:print(i,n)
print('h',len(H),len(S))
