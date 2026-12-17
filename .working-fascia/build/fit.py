from join import *
import trimesh as tr
a=[o.translate((195,0,0)) for o in loadb('../nearr2').Solids()]
feet=[o.translate((195,0,0)) for o in c.importers.importStep('14A Front corners.step').val().Solids()]
for i in [0,2]:
 j=14 if i==0 else 9
 n=-1 if i==0 else 1
 f=feet[i]
 for face in f.Faces():
  v=bb(face)
  if v[5]>-519.8 and face.Area()>1 and v[4]>-521 and i==2:print(*v,round(face.Area(),2))
 for o in [a[16],a[16].rotate((0,0,0),(0,0,1),90).translate((195*n,195,0))]:
  for q in f.intersect(o).Solids():show('lip',q)
