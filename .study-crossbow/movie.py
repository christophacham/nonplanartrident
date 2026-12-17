from look import *
from sweep import tmotion
import subprocess
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
colors2=['#087b76','#B14A15','#435BA2','#AC2738']
def font(n,wt='SemiBold'):return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+wt+'.ttf',n)
def setup(size=(1776,644),ratio=1.25):
 sc=scenes()
 w=vtk.vtkRenderWindow();w.SetOffScreenRendering(True)
 nx,ny=[int(k*ratio)for k in size];w.SetSize(nx,ny);w.SetMultiSamples(0)
 r=vtk.vtkRenderer();w.AddRenderer(r);r.SetBackground(.854,.886,.92);r.SetBackground2(.965,.98,.99);r.GradientBackgroundOn()
 actors=[]
 for i,group in enumerate(sc):
  for (idx,t,j,name,c),m in group.items():
   pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices),deep=True))
   cc=vtk.vtkCellArray();cc.SetData(3,numpy_to_vtkIdTypeArray(m.faces.ravel(),deep=True))
   b=vtk.vtkPolyData();b.SetPoints(pts);b.SetPolys(cc);b.GetPointData().SetNormals(numpy_to_vtk(np.ascontiguousarray(m.vertex_normals),deep=True))
   mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(b);a=vtk.vtkActor();a.SetMapper(mapper)
   p=a.GetProperty();p.SetColor(*[j/255 for j in bytes.fromhex(c)]);p.SetSpecular(.14);p.SetSpecularPower(32);p.SetInterpolationToPhong();p.SetAmbient(.315);p.SetDiffuse(.85)
   r.AddActor(a);actors.append((idx,t,a))
 light=vtk.vtkLightKit();light.SetKeyLightIntensity(1.05);light.SetKeyLightAzimuth(-30);light.SetKeyLightElevation(48);light.SetKeyToFillRatio(2.1);light.SetKeyToHeadRatio(5);light.SetKeyToBackRatio(2.1);light.AddLightsToRenderer(r)
 r.UseFXAAOn()
 cam=r.GetActiveCamera();cam.ParallelProjectionOn();cam.SetPosition(0,-950,208);cam.SetFocalPoint(0,0,0);cam.SetViewUp(0,0,1);cam.SetParallelScale(62.5)
 capture=vtk.vtkWindowToImageFilter();capture.SetInput(w);capture.ReadFrontBufferOff()
 def draw(lift,angle,dy,ori,ref):
  for i,t,a in actors:
   tr=np.eye(4)
   if t=='lever':tr=T(delta+[0,dy,0])@S.rot(angle)@T(-delta)
   elif t=='context':tr=T([0,dy,0])
   else:tr=tmotion(i,t,lift)
   a.SetVisibility(ref or t not in ('lever','context'))
   tr=T([(i-1.5)*86.2,0,0])@yaw(ori)@T([-16,-12,-110])@tr
   mat=vtk.vtkMatrix4x4();mat.DeepCopy(tr.ravel());a.SetUserMatrix(mat)
  r.ResetCameraClippingRange();w.Render();capture.Modified();capture.Update();buf=capture.GetOutput();v=vtk_to_numpy(buf.GetPointData().GetScalars()).reshape(ny,nx,3)
  return Image.fromarray(v[::-1]).resize(size,Image.Resampling.LANCZOS)
 return draw
def create():
 still='still' in sys.argv
 dark='#162d3c';mut='#456174'
 centers=[216+444*i+12 for i in range(4)]
 face=Image.new('RGB',(1800,1000),'#f8fafb')
 d=ImageDraw.Draw(face);draw=setup(ratio=1.75 if still else 1.1)
 d.text((34,16),'TRIDENT 250     /     CROSSBOW',font=font(23),fill=mut)
 d.text((32,50),'Four ways to lower the cutter pin',font=font(42),fill=dark)
 for j,(cnt,lab,note) in enumerate(zip(centers,['A    Guided pin','B    Direct horn','C    Pivot + stop','D    V14 twin guides'],['18 parts   /   1 spring','12 parts   /   0 springs','15 parts   /   0 springs','27 parts   /   2 springs'])):
  d.text((cnt,835),lab,font=font(32),fill=colors2[j],anchor='ma')
  d.text((cnt,887),note,font=font(25,'Regular'),fill=dark,anchor='ma')
 d.text((35,949),'Count includes each dock and its fasteners. The post and cutter references are excluded.',font=font(22,'Regular'),fill=mut)
 data=np.loadtxt(folder/'press.csv',skiprows=1,delimiter=',',usecols=(1,2))[:77]
 def paint(label,lift,a,dy,orient,ref):
  im=face.copy();pen=ImageDraw.Draw(im)
  pen.text((1760,27),label,font=font(29),fill=dark,anchor='ra')
  pen.text((1760,72),f'Pin drop  {13-lift:.1f} mm     /     Lever  {a:.1f}°',font=font(23,'Regular'),fill=mut,anchor='ra')
  im.paste(draw(lift,a,dy,orient,ref),(12,145))
  return im
 if still:
  for name,desc,h,dgr,ref in [('Mounted comparison','Deployed at the lever',0,-54,True),('Drive faces','Actuators seen from the rear',6.5,-139,False)]:
   im=paint(desc,h,0,0,dgr,ref)
   im.save(out/(name+'.png'));im.thumbnail((995,560));im.save(folder/(name+'.png'))
  return
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1800x1000','-r','18','-i','-','-an','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',str(out/'Four cutter mechanisms.mp4')]
 pipe=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 def phase(label,a,b,num,hold=0,ref=True):
  print(label,flush=True)
  for j,u in enumerate(np.linspace(0,1,num)):
   h,dy,yw=np.array(a)+(np.array(b)-a)*(u*u*(3-2*u));deg_=np.interp(dy,data[:,1],data[:,0])
   im=paint(label,h,deg_,dy,yw,ref);buf=im.tobytes()
   for k in range(hold+1 if j==num-1 else 1):pipe.stdin.write(buf)
 start=[13,0,-54];down=[0,0,-54];end=[0,data[-1,1],-54]
 phase('Parked',start,start,1,16)
 phase('Lower the pins',start,down,36,12)
 phase('Trial press',down,end,35,14)
 phase('Release',end,down,25,6)
 phase('Retract',down,start,29,9)
 phase('Drive side  /  references hidden',start,[13,0,-139],44,7,False)
 phase('Deploy', [13,0,-139],[0,0,-139],34,10,False)
 phase('Return to park',[0,0,-139],[13,0,-139],32,12,False)
 pipe.stdin.close();assert not pipe.wait()
if __name__=='__main__':create()
