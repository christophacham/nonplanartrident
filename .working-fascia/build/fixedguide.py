r=open('../render.py').read().replace('ren.AddActor(ob)','ren.AddActor(ob)\n return ob').replace("show('black',","frame=show('fixblack',").replace("show('red',","show('fineaccent',").replace("show('display',","show('52',")
r=r.split('for i,d in enumerate')[0]
exec(r)
for i,col in enumerate([(.15,.63,.89),(.99,.67,.12),(.10,.73,.53),(.87,.26,.45)]):show(f'../w{i}',col,.12)
for name,where,center,width,scale in [('FixedInside',(.10,1,.58),(-98,-7,-562),740,50),('FixedRoute',(-.55,-.9,1.7),(-98,-7,-562),740,52)]:
 if name=='FixedRoute':
  frame.GetProperty().SetOpacity(.13); ren.SetUseDepthPeeling(True); win.SetAlphaBitPlanes(1);win.SetMultiSamples(0);ren.SetMaximumNumberOfPeels(20)
 cam=ren.GetActiveCamera();cam.SetViewUp(0,0,1);cam.SetFocalPoint(*center);cam.SetPosition(*[c+400*t for c,t in zip(center,where)]);cam.ParallelProjectionOn()
 win.SetSize(1250,width);cam.SetParallelScale(scale);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(f'{name}.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
