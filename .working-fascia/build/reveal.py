import vtk
r=open('../render.py').read().split("show('black'")[0].replace('ren.AddActor(ob)','ren.AddActor(ob)\n return ob')
for name,model,mode in [('OpenBare','openlive',0),('ClosedBare','closedlive',0),('OpenEntry','openlive',1),('OpenTrace','openlive',2)]:
 exec(r)
 frame=show(model,(.325,.35,.39),.13)
 ren.SetBackground(.955,.964,.972);ren.UseFXAAOn()
 for where,intensity in [((-.7,.25,1),.88),((-.2,1,.25),.59),((.75,-.35,.1),.50)]:
  l=vtk.vtkLight();l.SetPosition(*where);l.SetFocalPoint(0,0,0);l.SetIntensity(intensity);ren.AddLight(l)
 if mode:
  show('52',(.19,.217,.235),.23)
  for i,col in enumerate([(.10,.60,.89),(.99,.62,.10),(.04,.71,.50),(.85,.20,.32)]):show(f'../w{i}',col,.10)
 if mode==2:
  frame.GetProperty().SetOpacity(.13); ren.SetUseDepthPeeling(True); win.SetAlphaBitPlanes(1);win.SetMultiSamples(0);ren.SetMaximumNumberOfPeels(20)
 cam=ren.GetActiveCamera();cam.SetViewUp(0,0,1)
 cen=(-98,-12,-555);look=[(.11,1,.45),(.15,1,.60),(-.53,-.8,1.6)][mode]
 cam.SetFocalPoint(*cen);cam.SetPosition(*[a+400*d for a,d in zip(cen,look)]);cam.ParallelProjectionOn()
 win.SetSize(1240,700);cam.SetParallelScale([51,52,55][mode]);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(f'{name}.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
 win.Finalize()
