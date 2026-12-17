import sys
r=open('../render.py').read().split("show('black'")[0].replace('ren.AddActor(ob)','ren.AddActor(ob)\n return ob')
exec(r)
mode=sys.argv[1];options=sys.argv[2:]
show(mode,(.315,.344,.37),.18)
if options:
 for a in options:show(a,(.97,.16,.13),.22)
ren.SetBackground(.96,.97,.98);ren.UseFXAAOn()
for where,intensity in [((-.6,-.7,.88),.82),((-.45,.83,.3),.48),((.6,.28,.03),.47),((.4,-.4,-1),.36)]:
 l=vtk.vtkLight();l.SetPosition(*where);l.SetFocalPoint(0,0,0);l.SetIntensity(intensity);ren.AddLight(l)
for i,(look,cen,scale,wh) in enumerate([((-.84,-.39,-.78),(-6,191,-550),47,(1140,550)),((-1,0,0),(-8,157.87,-551.92),39,(680,632)),((-1,-.35,.39),(-6,192,-551),62,(1190,457))]):
 cam=ren.GetActiveCamera();cam.SetViewUp(0,0,1);cam.SetFocalPoint(*cen);cam.SetPosition(*[a+500*d for a,d in zip(cen,look)]);cam.ParallelProjectionOn()
 win.SetSize(*wh);cam.SetParallelScale(scale);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(f'{mode}angle{i}.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
