from pathlib import Path
import zipfile,sys,numpy as np,xml.etree.ElementTree as ET
side=sys.argv[1];idx=['Left','Right','Rear','Mesh'].index(side)+1
folder=Path(('Zplate' if idx<4 else 'Uplate')+side)
r=open('../render.py').read().split("show('black'")[0].replace('ren.AddActor(ob)','ren.AddActor(ob)\n return ob')
exec(r)
ren.SetBackground(.968,.970,.980);ren.UseFXAAOn()
for pos,power in [((-.5,-.68,1),.85),((.8,-.4,.55),.53),((-.4,.8,.35),.4)]:
 l=vtk.vtkLight();l.SetPosition(*pos);l.SetFocalPoint(0,0,0);l.SetIntensity(power);ren.AddLight(l)
if idx<3:
 m=[(side+' grille',170,160),(side+' center clamp',44,246),(side+' end clamp x2',83,260),(side+' end clamp x2',123,269)]
 if idx==2:m.extend([('Right fan spacer x2',295,55),('Right fan spacer x2',218,52)])
elif idx==3:m=[('Rear grille',170,160)]
else:m=[('Side mesh x2',170,77),('Side mesh x2',170,160),('Rear mesh x2',123,243),('Rear mesh x2',217,243)]
for name,x,y in m:show('upgrade/'+name,(.24,.26,.28)).SetPosition(x-170,y-160,0)
cam=ren.GetActiveCamera();cam.ParallelProjectionOn();cam.SetViewUp(0,0,1);cam.SetPosition(0,-185,690);cam.SetFocalPoint(0,0,6);cam.SetParallelScale(180)
for n,t in [(512,''),(128,'_small')]:
 win.SetSize(n,n);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(str(folder/f'plate_1{t}.png'));writer.SetInputConnection(f.GetOutputPort());writer.Write()
with zipfile.ZipFile(folder/'studio.3mf') as src,zipfile.ZipFile(f'upgrade/0{idx} - {side}.3mf','w',zipfile.ZIP_DEFLATED) as dest:
 for f in src.namelist():
  assert not f.endswith('.gcode')
  if f not in ['Metadata/plate_1.png','Metadata/plate_1_small.png']:dest.writestr(f,src.read(f))
 for t in ('','_small'):dest.write(folder/f'plate_1{t}.png',f'Metadata/plate_1{t}.png')
