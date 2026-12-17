from revise import *
from zipfile import ZipFile
from io import BytesIO
import shutil
src=Path.home()/'Downloads'
s=src/'R2 curved front - five parts.step'
shutil.copyfile(s,out/'R2 curved front - five parts.step')
with ZipFile(src/'R2 curved front meshes.zip') as z:
 for fn in z.namelist():
  if not fn.lower().endswith('.stl'):continue
  b=tr.load(BytesIO(z.read(fn)),file_type='stl')
  b.update_faces(b.nondegenerate_faces()&b.unique_faces());b.remove_unreferenced_vertices()
  print(fn,len(b.faces),b.is_volume,b.bounds.round(3).flatten(),round(b.volume,2))
  if b.extents[0]>300:n='live'
  else:n=('left' if b.center_mass[0]<-195 else 'right')+('pad' if b.extents[2]<12 else 'shell')
  b.apply_translation([195,0,0]);b.export(n+'.stl')
r=c.importers.importStep(str(s)).val()
print(r.isValid(),len(r.Solids()))
for q in r.Solids():
 show('live',q)
 print(q.isValid())
