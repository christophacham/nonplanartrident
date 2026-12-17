from twin import *
import trimesh as tm
from PIL import Image,ImageDraw,ImageFont
import vtk
from vtk.util import numpy_support as vn
from functools import lru_cache
exec(Path('../Close/movie.py').read_text().split('def rgb')[1].split('win=vtk')[0].join(['def rgb','']))
def mesh(g):
 v,f=g.tessellate(.015,.1);return tm.Trimesh([p.toTuple() for p in v],f)
def render(items,eye,focus,scale,w=750,h=850,bg='#eef2f4',up=(0,0,1)):
 win=vtk.vtkEGLRenderWindow();win.SetOffScreenRendering(1);win.SetSize(w,h);win.SetMultiSamples(4)
 ren=vtk.vtkRenderer();win.AddRenderer(ren);ren.SetBackground(rgb(bg))
 for i,col in items:
  m=i if hasattr(i,'triangles') else mesh(i)
  ren.AddActor(actor(m,col))
 cam=ren.GetActiveCamera();cam.SetPosition(*eye);cam.SetViewUp(*up);cam.SetFocalPoint(*focus);cam.ParallelProjectionOn();cam.SetParallelScale(scale);ren.ResetCameraClippingRange()
 snap=vtk.vtkWindowToImageFilter();snap.SetInput(win);snap.ReadFrontBufferOff();snap.ShouldRerenderOff()
 win.Render();snap.Modified();snap.Update()
 b=vn.vtk_to_numpy(snap.GetOutput().GetPointData().GetScalars()).reshape(h,w,3)[::-1]
 im=Image.fromarray(b.copy());win.Finalize();return im
if __name__=='__main__':
 s=cq.Shape.importBrep('twin.brep')
 f=fan()
 print('interference',f.intersect(s).Volume(),bounds(f))
 for i,(e,ff) in enumerate([((800,-360,360),True),((800,0,150),False),((-900,-330,335),True)]):
  g=[(s,'#168e95')]+([(f,'#313c4b')] if ff else [])
  if i==1:g=[(s.intersect(box(-10,10,-128,128,0,320)),'#168e95')]
  render(g,e,(0,0,150),175,590,720).save(f'ref/look{i}.png')
