import sys
r=open('../render.py').read().split("show('black'")[0].replace('ren.AddActor(ob)','ren.AddActor(ob)\n return ob')
exec(r)
m=sys.argv[1]
frame=show(m,(.32,.35,.388),.15)
ren.SetBackground(.96,.97,.98);ren.UseFXAAOn()
for where,intensity in [((-.48,.25,1),.78),((.2,1,.25),.58),((.75,-.35,.1),.48),((-.5,.28,-1),.35)]:
 l=vtk.vtkLight();l.SetPosition(*where);l.SetFocalPoint(0,0,0);l.SetIntensity(intensity);ren.AddLight(l)
for i,(look,cen,scale,sz) in enumerate([((-.08,1,.34),(0,-28,-549),63,(1240,430)),((.55,1,.26),(85,-24,-555),55,(760,542)),((-.1,.2,-1),(0,-35,-560),60,(900,500)),((.11,1,.6),(-98,-12,-555),52,(870,535)),((.36,1,.63),(0,-17,-546),83,(1170,570))]):
 if i==3:
  show('52',(.19,.217,.235),.23)
  for j,col in enumerate([(.10,.60,.89),(.99,.62,.10),(.04,.71,.50),(.85,.20,.32)]):show(f'../w{j}',col,.10)
 cam=ren.GetActiveCamera();cam.SetViewUp(0,0,1);cam.SetFocalPoint(*cen);cam.SetPosition(*[a+400*d for a,d in zip(cen,look)]);cam.ParallelProjectionOn()
 win.SetSize(*sz);cam.SetParallelScale(scale);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(f'{m}-{i}.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
