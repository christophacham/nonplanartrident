from pathlib import Path
src=Path('fixedguide.py').read_text().replace('fixblack','openrear').replace('FixedInside','OpenInside').replace('FixedRoute','OpenRoute').replace('(-98,-7,-562),740,50','(-98,-18,-554),680,46').replace('(-98,-7,-562),740,52','(-98,-18,-554),680,49')
exec(src)
s=src.split("for i,col")[0].replace("show('52',(.105,.145,.176),.3)","")
exec(s)
cam=ren.GetActiveCamera();cam.SetViewUp(0,0,1);cam.SetFocalPoint(-93,-15,-553);cam.SetPosition(-70,310,-435);cam.ParallelProjectionOn()
win.SetSize(1180,690);cam.SetParallelScale(46);ren.ResetCameraClippingRange();win.Render()
f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
writer=vtk.vtkPNGWriter();writer.SetFileName('OpenRear.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
