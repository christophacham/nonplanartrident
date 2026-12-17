import sys,zipfile
from pathlib import Path
side=sys.argv[1]
root=Path('final'+side)
design={'E':[(6,170,160)],'D':[(1,170,160)],'Test':[(4,143,160),(5,197,160)],'A':[(0,170,110),(2,170,262)],'B':[(1,170.9,117),(3,170,266)],'C':[(1,170.9,110),(2,170,260)]}
title={'E':'Test a cable tie','D':'02 Power only - tie bridges','A':'Full set A - 01 and 03','B':'Full set B - 02 and 04','C':'Reprint only - 02 and 03','Test':'Test the M3 joint'}[side]
r=Path('../.working-fascia/render.py').read_text().split("show('black'")[0].replace('ren.AddActor(ob)','ren.AddActor(ob)\n return ob')
exec(r)
ren.SetBackground(.953,.964,.974);ren.UseFXAAOn()
for pos,power in [((-.48,-.62,1),.75),((.75,-.5,.38),.65),((-.34,.85,.5),.37)]:
 l=vtk.vtkLight();l.SetPosition(*pos);l.SetFocalPoint(0,0,0);l.SetIntensity(power);ren.AddLight(l)
for idx,x,y in design[side]:
 show(str(root/f'body{idx}'),(.274,.304,.342),.15).SetPosition(x-170,y-160,0)
cam=ren.GetActiveCamera();cam.ParallelProjectionOn();cam.SetViewUp(0,0,1);cam.SetPosition(0,-225,730);cam.SetFocalPoint(0,0,4);cam.SetParallelScale(14 if side=='E' else 179 if side!='Test' else 55)
for n,t in [(512,''),(128,'_small')]:
 win.SetSize(n,n);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(str(root/f'plate_1{t}.png'));writer.SetInputConnection(f.GetOutputPort());writer.Write()
out=Path('kit')/(title+'.3mf')
with zipfile.ZipFile(root/'studio.3mf') as src,zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as dest:
 for name in src.namelist():
  assert not name.endswith('.gcode')
  if not name.endswith('.png'):dest.writestr(name,src.read(name).replace(b'value="front.3mf"',b'value="Heat-set deck with tie bridges.3mf"') if name=='Metadata/model_settings.config' else src.read(name))
 for t in ('','_small'):dest.write(root/f'plate_1{t}.png',f'Metadata/plate_1{t}.png')
(root/'filename.txt').write_text(str(out.resolve()))
