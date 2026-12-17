from rearverify import *
from pathlib import Path
for j,q in enumerate(p):q.export(f'printview{j}.stl')
r=open('../render.py').read().split("show('black'")[0].replace('ren.AddActor(ob)','ren.AddActor(ob)\n return ob')
def picture(mode,where,center,size,wh):
 exec(r,globals())
 if mode=='onbed':
  show('printview0',(.235,.26,.29),.14);show('printview1',(.905,.04,.055),.12)
  plate=tr.creation.box([340,320,3]);plate.apply_translation([170,160,-1.525]);plate.export('hplate.stl')
  show('hplate',(.45,.49,.526),.07)
  for x,y,X,Y in [(a,0,a,320) for a in range(0,341,20)]+[(0,a,340,a) for a in range(0,321,20)]:
   line=vtk.vtkLineSource();line.SetPoint1(x,y,-.008);line.SetPoint2(X,Y,-.008)
   mp=vtk.vtkPolyDataMapper();mp.SetInputConnection(line.GetOutputPort())
   ob=vtk.vtkActor();ob.SetMapper(mp);ob.GetProperty().SetColor(.59,.62,.645);ob.GetProperty().SetLineWidth(1.4);ren.AddActor(ob)
 elif mode=='beforewing':show('openlive',(.30,.336,.38),.14)
 else:
  show('backlive',(.30,.336,.38),.14)
  if mode=='routing':
   show('52',(.19,.217,.235),.23)
   for j,col in enumerate([(.10,.60,.89),(.99,.62,.10),(.04,.71,.50),(.85,.20,.32)]):show(f'../w{j}',col,.10)
 ren.SetBackground(.96,.97,.98);ren.UseFXAAOn()
 for direction,intensity in [((-.66,.2,1),.87),((.4,1,.25),.71),((.6,-.6,.2),.54),((-.6,.1,-1),.18)]:
  light=vtk.vtkLight();light.SetPosition(*direction);light.SetFocalPoint(0,0,0);light.SetIntensity(intensity);ren.AddLight(light)
 cam=ren.GetActiveCamera();cam.SetViewUp(0,0,1);cam.SetFocalPoint(*center);cam.SetPosition(*[a+600*d for a,d in zip(center,where)]);cam.ParallelProjectionOn()
 win.SetSize(*wh);cam.SetParallelScale(size);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(f'{mode}.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
 win.Finalize()
for name in ['beforewing','afterwing']:picture(name,(-.55,1,.23),(80,-27,-551),58,(900,550))
picture('onbed',(.45,-1,.91),(170,160,15),164,(1020,720))
picture('routing',(.27,1,.54),(0,-19,-549),78,(1420,580))
