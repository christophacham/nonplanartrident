import zipfile, json, sys, re
from pathlib import Path
out=Path('../outputs/R2 250/Slim front')
def decorate(which,filename):
 r=open("render.py").read().replace("show('display',(.105,.145,.176),.3)","").split("for i,d in enumerate")[0]
 if which=='efficient':r=r.replace("'black'","'opt0'").replace("'red'","'opt1'")
 exec(r,globals())
 cam=ren.GetActiveCamera();cam.SetViewUp(0,0,1);cam.SetFocalPoint(0,-19,-550);cam.SetPosition(-220,-415,-185);cam.ParallelProjectionOn();cam.SetParallelScale(166);ren.ResetCameraClippingRange()
 with zipfile.ZipFile(which+'/studio.3mf') as z,zipfile.ZipFile(out/filename,'w',zipfile.ZIP_DEFLATED) as new:
  for node in z.namelist():
   assert not node.endswith('gcode')
   new.writestr(node,z.read(node))
  for size,label in [(512,''),(128,'_small')]:
   win.SetSize(size,size);win.Render()
   f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
   writer=vtk.vtkPNGWriter();writer.SetFileName(which+'/plate_1'+label+'.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
   new.write(which+'/plate_1'+label+'.png','Metadata/plate_1'+label+'.png')
 win.Finalize()
def inspect(which):
 xyz=[]
 with open(which+'/plate_1.gcode') as inp:
  start=False
  for line in inp:
   if line.startswith('; CHANGE_LAYER'):
    if start:break
    start=True
   if start and line.startswith(('G1 ','G2 ','G3 ')) and ' E' in line:
    xy=re.search(r'X([-0-9.]+) Y([-0-9.]+)',line)
    if xy:xyz.append((float(xy[1]),float(xy[2])))
 x,y=zip(*xyz)
 j=json.load(open(which+'/result.json'))['sliced_plates'][0]
 print(which,'first layer',min(x),max(x),min(y),max(y), 'changes',j['filament_change_times'],'minutes',j['total_predication']/60,'filament',j['filaments'], 'warning',j['warning_message'])
for q,f in [('orig','H2S - full red trim.3mf'),('efficient','H2S - black hood stripe.3mf')]:
 inspect(q);decorate(q,f)
