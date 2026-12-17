import zipfile,sys
from pathlib import Path
side=sys.argv[1]
folder=Path('flushplate'+side)
r=open('../render.py').read().split("show('black'")[0].replace('ren.AddActor(ob)','ren.AddActor(ob)\n return ob')
exec(r)
ren.SetBackground(.97,.975,.98)
for s,k in [((-.5,-.65,1.1),.82),((.73,-.55,.4),.54),((-.42,.8,.45),.47)]:
 l=vtk.vtkLight();l.SetPosition(*s);l.SetFocalPoint(0,0,0);l.SetIntensity(k);ren.AddLight(l)
show('flankpack/'+side+' skirt',(.26,.28,.31),.12)
if side=='Right':
 for x,y in [(-121,91),(121,-91)]:show('flankpack/Right fan spacer - print two',(.26,.28,.31)).SetPosition(x,y,0)
cam=ren.GetActiveCamera();cam.ParallelProjectionOn();cam.SetViewUp(0,0,1);cam.SetPosition(140,-310,660);cam.SetFocalPoint(0,0,3);cam.SetParallelScale(202);ren.UseFXAAOn()
for n,t in [(512,''),(128,'_small')]:
 win.SetSize(n,n);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(str(folder/f'plate_1{t}.png'));writer.SetInputConnection(f.GetOutputPort());writer.Write()
with zipfile.ZipFile(folder/'studio.3mf') as src,zipfile.ZipFile('flankpack/H2S - '+side+' skirt.3mf','w',zipfile.ZIP_DEFLATED) as dest:
 for f in src.namelist():
  assert not f.endswith('.gcode')
  if f not in ['Metadata/plate_1.png','Metadata/plate_1_small.png']:dest.writestr(f,src.read(f))
 for t in ('','_small'):dest.write(folder/f'plate_1{t}.png',f'Metadata/plate_1{t}.png')
