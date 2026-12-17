from pathlib import Path
r=Path('../../render.py').read_text().split("show('black'")[0].replace('ren.AddActor(ob)','ren.AddActor(ob)\n return ob')
exec(r)
ren.SetBackground(.915,.93,.94);ren.SetBackground2(.985,.99,.995);ren.GradientBackgroundOn()
ren.UseFXAAOn()
ren.SetUseSSAO(True);ren.SetSSAORadius(2.1);ren.SetSSAOBias(.185);ren.SetSSAOKernelSize(140);ren.SetSSAOBlur(True)
win.SetMultiSamples(0)
for d,c in [((.58,-.85,1.25),1.27),((.4,.87,.3),.46),((.1,-.51,-.74),.34),((-.8,-.42,.94),.69)]:
 l=vtk.vtkLight();l.SetPosition(*d);l.SetFocalPoint(0,0,0);l.SetIntensity(c);ren.AddLight(l)
a=show('liveleft',(.29,.313,.34),.155)
a.GetProperty().SetAmbient(.22)
cam=ren.GetActiveCamera();cam.ParallelProjectionOn()
for dest,look,cen,scale,wh in [
 ('pack/Wave detail',(1,-.225,.31),(-359,181,-254),60,(1540,738)),
 ('mark',(1,-.18,.32),(-359,181,-260.75),23,(1000,580)),
 ('straight',(1,0,.05),(-359,181,-254),54,(1440,590))]:
 cam.SetViewUp(0,0,1);cam.SetFocalPoint(*cen);cam.SetPosition(*[a+500*d for a,d in zip(cen,look)])
 win.SetSize(*wh);cam.SetParallelScale(scale);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(dest+'.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
