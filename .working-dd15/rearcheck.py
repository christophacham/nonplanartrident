from common import *
from collar import collar,cyl,cub
import pymeshlab as ml
exec((root/'outputs/Level/plots.py').read_text().split('from twin import *')[1].split('if __name__')[0].replace('../Close/movie.py',str(root/'outputs/Close/movie.py')))
v=cq.importers.importStep(str(out/'DD15 - captive front cover.step')).val()
p=tm.load(out/'DD15 - print face down.stl')
mm=tm.load('volume.stl')
ms=ml.MeshSet();ms.add_mesh(ml.Mesh(p.vertices.copy(),p.faces.astype(np.int32)));ms.compute_selection_by_self_intersections_per_face()
print('STEP',v.isValid(),len(v.Solids()),'STL',p.body_count,p.is_watertight,p.is_volume,ms.current_mesh().face_selection_array().sum(),flush=True)
for s in [-1,1]:
 x=s*16.135
 print('passage',s,v.intersect(cyl(x,1.729,-32,-12)).Volume())
 for y in [-20.49,-20.1,-19.2,-17.19,-17.114,-16.7,-15.75]:
  a=v.intersect(cq.Face.makePlane(120,120,(0,y,0),(0,1,0)))
  f=[(round(f.Area(),4),len(f.innerWires()),box(f)[[0,1,4,5]].round(3)) for f in a.Faces() if (box(f)[0]<x<box(f)[1] and box(f)[4]<20)]
  if s==1:print(y,f)
 print('axial shaft head',s, v.intersect(cyl(x,2.75,-31,-20.6885)).Volume())
 print('collar to fan opening',collar(s).distance(current(1)))
parts=[(mm,'#dd653c')]
for i,(offset,focus,scale,w,h) in enumerate([((0,210,0),(0,-20,26),14,1850,810),((0,210,0),(16.135,-20,19.5),5.9,1050,838),((0,210,0),(-16.135,-20,19.5),5.9,1050,838),((0,210,0),(0,-20,47),36,1260,1410),((80,230,-40),(16.135,-20,19.5),6.1,1030,800)]):
 im=render(parts,tuple(np.array(focus)+offset),focus,scale,w,h,bg='#eef3f8')
 im.save('back%d.png'%i);im.thumbnail((800,425));im.save('back%dp.png'%i)
