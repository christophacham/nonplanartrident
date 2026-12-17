from pathlib import Path
import sys
exec(Path('../../.working-fascia/waves/bezel/render_wave.py').read_text().split("a=show(")[0].replace("../../render.py","../../.working-fascia/render.py").replace("UseSSAO(True)","UseSSAO(True)"))
cam=ren.GetActiveCamera();cam.ParallelProjectionOn()
def image(dest,look,cen,scale,wh):
 cam.SetViewUp(0,0,1);cam.SetFocalPoint(*cen);cam.SetPosition(*[a+500*d for a,d in zip(cen,look)])
 win.SetSize(*wh);cam.SetParallelScale(scale);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(dest+'.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
if __name__=='__main__':
 for p in sys.argv[1:]:
  ren.RemoveAllViewProps()
  b=show(p,(.275,.299,.328),.158)
  image(p,(.36,-1,.33),(-36,0,-13),42,(1040,410))
  image(p+'under',(-.15,-1,-.7),(-36,0,-13),40,(1010,350))
