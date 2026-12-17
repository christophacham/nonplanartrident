from graphics import *
import subprocess
from PIL import ImageFont
def camera(dims,eye,pt,ht,g):
 w=vtk.vtkRenderWindow();w.SetOffScreenRendering(True);w.SetSize(dims[0]*2,dims[1]*2)
 w.SetMultiSamples(0)
 r=vtk.vtkRenderer();w.AddRenderer(r);r.SetBackground(.853,.89,.92);r.SetBackground2(.967,.978,.989);r.GradientBackgroundOn()
 actors=[]
 for (tag,c),m in g.items():
  pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices),deep=True))
  cc=vtk.vtkCellArray();cc.SetData(3,numpy_to_vtkIdTypeArray(m.faces.ravel(),deep=True))
  b=vtk.vtkPolyData();b.SetPoints(pts);b.SetPolys(cc);b.GetPointData().SetNormals(numpy_to_vtk(np.ascontiguousarray(m.vertex_normals),deep=True))
  mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(b);a=vtk.vtkActor();a.SetMapper(mapper)
  p=a.GetProperty();p.SetColor(*[j/255 for j in bytes.fromhex(c)]);p.SetSpecular(.14);p.SetSpecularPower(32);p.SetInterpolationToPhong();p.SetAmbient(.315);p.SetDiffuse(.84)
  r.AddActor(a);actors.append((tag,a))
 light=vtk.vtkLightKit();light.SetKeyLightIntensity(1.03);light.SetKeyLightAzimuth(-29);light.SetKeyLightElevation(48);light.SetKeyToFillRatio(2.1);light.SetKeyToHeadRatio(5);light.SetKeyToBackRatio(2.1);light.AddLightsToRenderer(r)
 r.UseFXAAOn()
 cam=r.GetActiveCamera();cam.ParallelProjectionOn();pt=np.array(pt)
 cam.SetPosition(*(pt+np.array(eye)*380));cam.SetFocalPoint(*pt);cam.SetViewUp(0,0,1);cam.SetParallelScale(ht/2);r.ResetCameraClippingRange()
 capture=vtk.vtkWindowToImageFilter();capture.SetInput(w);capture.ReadFrontBufferOff()
 def draw(travel,angle,dy):
  for tag,a in actors:
   tr=np.eye(4)
   if tag.isdigit():tr=mm(tag,travel)
   elif tag=='Lever':tr=T(home+[0,dy,0])@S.rot(angle)@T(-home)
   elif tag=='Head':tr=T([0,dy,0])
   elif tag=='Caddy':tr=T([0,dy+10*sin(radians(angle))+1.744*(1-cos(radians(angle))),0])
   else:continue
   mat=vtk.vtkMatrix4x4();mat.DeepCopy(tr.ravel());a.SetUserMatrix(mat)
  r.ResetCameraClippingRange();w.Render();capture.Modified();capture.Update();buf=capture.GetOutput();v=vtk_to_numpy(buf.GetPointData().GetScalars()).reshape(dims[1]*2,dims[0]*2,3)
  return Image.fromarray(v[::-1]).resize(dims,Image.Resampling.LANCZOS)
 return draw
def font(n,wt='SemiBold'):return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+wt+'.ttf',n)
def execute():
 g=combine();g.update(labelwire());small={(k,'FFB733' if k=='14' else c):m for (k,c),m in g.items() if not k.isdigit() or k=='14'}
 left=camera((745,644),[.52,-1,.39],[-354,9,-95],89,g)
 right=camera((767,644),[-.04,-1,1.12],[-341,27,-118.75],42,small)
 label1='Front-left upright   /   M3 screw dock';label2='Lever detail   /   Guide hidden'
 jobs=[(0,16,0,'Align with the cutter'),(1,22,13,'Lower the pin'),(2,9,0,'Take up the free travel'),(3,29,19,'Move the head rearward'),(4,25,19,'Release the lever'),(5,19,13,'Retract the pin'),(6,14,0,'Leave the dock')]
 angs=np.array([float(l.split()[2]) for l in (folder.parent/'.working-servo'/'inspect2.log').read_text().splitlines() if l.startswith('arc ')])
 assert len(angs)==20
 def poseX(i,t):
  if i==0:return 13,0,14*(1-t)
  if i==1:return 13*(1-t),0,0
  if i==2:return 0,0,angs[0]*t
  if i==3:return 0,19*t,np.interp(19*t,np.arange(20),angs)
  if i==4:
   y=angs[-1]*(1-t)
   return 0,np.interp(y,angs,np.arange(20)),y
  if i==5:return 13*t,0,0
  return 13,0,14*t
 def compose(i,t,label):
  lift,deg_,delta=poseX(i,t)
  im=Image.new('RGB',(1600,900),'#f7fafc');d=ImageDraw.Draw(im)
  d.text((35,23),'Trident V14   /   '+label,font=font(35),fill='#1b3543')
  d.text((1562,32),'CAD study     •     30A integrated CPAP',font=font(24),fill='#4c606e',anchor='ra')
  d.text((36,91),label1,font=font(23),fill='#445965')
  d.text((797,91),label2,font=font(23),fill='#445965')
  im.paste(left(lift,deg_,delta),(35,136));im.paste(right(lift,deg_,delta),(797,136))
  d.text((36,800),'Pin drop   %.1f mm'%(13-lift),font=font(27),fill='#112e41')
  d.text((797,800),'Lever   %.1f°'%deg_,font=font(27),fill='#112e41')
  d.text((36,848),'The guide carries the side load. Springs lift the slide as the horn rises.',font=font(21,'Regular'),fill='#415865')
  d.text((1562,848),'Trial motion only',font=font(21),fill='#415865',anchor='ra')
  return im
 if 'preview' in sys.argv:
  for i in (0,1,3):
   im=compose(i,1,jobs[i][-1]);im.thumbnail((700,405));im.save(folder/('movie'+str(i)+'.png'))
  return
 pipe=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1600x900','-r','18','-i','-','-an','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',str(out/'Twin guide cycle.mp4')],stdin=subprocess.PIPE)
 for i,num,end,title in jobs:
  for j,u in enumerate(np.linspace(0,1,num)):
   im=compose(i,u*u*(3-2*u),title)
   count=[8,10,11,17,9,8,10][i] if j==num-1 else 1
   if i==2 and j==num-1:im.save(out/'Servo contact.png')
   buf=im.tobytes()
   for _ in range(count):pipe.stdin.write(buf)
  print(i,title,flush=True)
 pipe.stdin.close();assert not pipe.wait()
if __name__=='__main__':execute()
