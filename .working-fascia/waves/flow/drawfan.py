from pathlib import Path
r=Path('../../render.py').read_text().split("show('black'")[0]
exec(r)
ren.SetBackground(.945,.953,.964);ren.UseFXAAOn()
for d,c in [((.82,-.85,1.25),1.15),((.4,.87,.3),.46),((.1,-.51,-.74),.34)]:
 l=vtk.vtkLight();l.SetPosition(*d);l.SetFocalPoint(0,0,0);l.SetIntensity(c);ren.AddLight(l)
show('liveleft',(.365,.395,.433),.2);show('intake',(.205,.22,.25),.14)
reader=vtk.vtkSTLReader();reader.SetFileName('intake.stl')
edges=vtk.vtkFeatureEdges();edges.SetInputConnection(reader.GetOutputPort());edges.FeatureEdgesOn();edges.SetFeatureAngle(30);edges.ColoringOff()
mapper=vtk.vtkPolyDataMapper(); mapper.SetInputConnection(edges.GetOutputPort()); mapper.ScalarVisibilityOff()
outline=vtk.vtkActor();outline.SetMapper(mapper); outline.GetProperty().SetLineWidth(3.2);outline.GetProperty().SetColor(.055,.071,.102);outline.SetPosition(.1,0,0);ren.AddActor(outline)
cam=ren.GetActiveCamera();cam.ParallelProjectionOn();cam.SetViewUp(0,0,1);cam.SetFocalPoint(-380,181,-369);cam.SetPosition(300,181,-369)
win.SetSize(1280,1184);cam.SetParallelScale(74);ren.ResetCameraClippingRange();win.Render()
f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
writer=vtk.vtkPNGWriter();writer.SetFileName('mount.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
