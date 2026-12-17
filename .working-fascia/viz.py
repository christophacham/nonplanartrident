r=open('render.py').read().replace('ren.AddActor(ob)','ren.AddActor(ob)\n return ob').replace('show(\'black\',','frame=show(\'black\',')
r=r.split('for i,d in enumerate')[0]
exec(r)
for i,col in enumerate([(.44,.55,.61),(.79,.49,.18),(.16,.48,.46),(.4,.39,.53)]):show(f'w{i}',col,.12)
for name,where,center,width,scale in [('Cover',(-.42,-1,.74),(0,-28,-553),542,72),('Cable guide',(.36,1,.45),(-88,-8,-562),800,57),('Cable path',(-.42,-.68,1),(-91,-14,-560),850,52)]:
 if name=='Cable path':
  frame.GetProperty().SetOpacity(.19); ren.SetUseDepthPeeling(True); win.SetAlphaBitPlanes(1);win.SetMultiSamples(0);ren.SetMaximumNumberOfPeels(20)
 cam=ren.GetActiveCamera();cam.SetViewUp(0,0,1);cam.SetFocalPoint(*center);cam.SetPosition(*[c+400*t for c,t in zip(center,where)]);cam.ParallelProjectionOn()
 win.SetSize(1410,width);cam.SetParallelScale(scale);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(f'{name}.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
