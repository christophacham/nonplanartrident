from plot import *
from PIL import Image,ImageDraw,ImageFont
import subprocess
from functools import lru_cache
from pathlib import Path
@lru_cache(None)
def font(sz,b):
 return ImageFont.truetype('/usr/share/fonts/noto/NotoSans-'+('Bold' if b else 'Regular')+'.ttf',sz)
def record():
 win=vtk.vtkEGLRenderWindow();win.SetSize(1600,535);win.SetOffScreenRendering(1);win.SetMultiSamples(4)
 cam=vtk.vtkCamera();cam.SetPosition(24,-510,88);cam.SetFocalPoint(-16,0,2);cam.SetViewUp(0,0,1);cam.ParallelProjectionOn();cam.SetParallelScale(78)
 info=[]
 for i,file in enumerate(['../FullTilt/rear30.npz','C2_2.0.npz']):
  ren=vtk.vtkRenderer();win.AddRenderer(ren);ren.SetBackground(1,1,1);ren.SetViewport(.5*i,0,.5*(i+1),1)
  ren.SetActiveCamera(cam)
  g=np.load(file);p=g['p'].T.copy();t=g['t'].T;f=g['f'].T.copy();disp=g['disp'].T;vm=g['vm']
  lookup={tuple(sorted(v)):j for j,v in enumerate(f)}
  ff=np.zeros(len(f))-1
  for nd in [t[:,[0,1,2]],t[:,[0,1,3]],t[:,[0,2,3]],t[:,[1,2,3]]]:
   for k,v in enumerate(np.sort(nd,axis=1)):
    j=lookup.get(tuple(v))
    if j is not None:ff[j]=vm[k]
  assert ff.min()>=0
  m=vtk.vtkPolyData();pts=vtk.vtkPoints();pts.SetData(ns.numpy_to_vtk(p,deep=True));m.SetPoints(pts)
  fc=vtk.vtkCellArray();fc.SetData(3,ns.numpy_to_vtkIdTypeArray(f.astype('int64').flatten(),deep=True));m.SetPolys(fc)
  n=vtk.vtkPolyDataNormals();n.SetInputData(m);n.ConsistencyOn();n.AutoOrientNormalsOn();n.SetFeatureAngle(54);n.Update()
  mp=vtk.vtkPolyDataMapper();mp.SetInputConnection(n.GetOutputPort());mp.SetColorModeToDirectScalars()
  ac=vtk.vtkActor();ac.SetMapper(mp);ac.GetProperty().SetAmbient(.67);ac.GetProperty().SetDiffuse(.38);ren.AddActor(ac)
  ren.ResetCameraClippingRange()
  info.append((ren,m,pts,p,disp,ff))
 snap=vtk.vtkWindowToImageFilter();snap.SetInput(win);snap.ReadFrontBufferOff();snap.ShouldRerenderOff()
 def frame(t):
  ramp=lambda s:.5-.5*np.cos(np.pi*np.clip(s/2.4,0,1))
  F=156.075*ramp(t-.5)+(301.749-156.075)*ramp(t-4.1)
  for ren,m,pts,p,disp,ff in info:
   pts.SetData(ns.numpy_to_vtk(p+disp*F/30,deep=True))
   col=(color(np.minimum(1.,ff*F/(30*vmax)))[:,:3]*255).astype('uint8')
   m.GetCellData().SetScalars(ns.numpy_to_vtk(col,deep=True,array_type=vtk.VTK_UNSIGNED_CHAR));m.Modified()
  win.Render();snap.Modified();snap.Update()
  pixels=ns.vtk_to_numpy(snap.GetOutput().GetPointData().GetScalars()).reshape(535,1600,3)[::-1]
  im=Image.new('RGB',(1600,900),'white');im.paste(Image.fromarray(pixels),(0,190));draw=ImageDraw.Draw(im)
  def txt(x,y,v,sz,c=ink,b=0,anchor='lm'):draw.text((x,y),v,font=font(sz,b),fill=c,anchor=anchor)
  txt(44,44,'TRIDENT 250    /    REAR CARRIAGE    •    30° REAR LOW',22,accent,1)
  txt(1556,44,'Linear static load ramp   /   Deformation 1×',22,muted,0,'rm')
  draw.line((44,87,1556,87),fill='#d9e3ea',width=2)
  for i,(ren,m,pts,p,disp,ff) in enumerate(info):
   sag=[1.829806141467489,.54062681869][i]*F/30
   txt(44+800*i,136,['Current arm','Compact prototype'][i],32,ink,1)
   txt(44+800*i,178,f'Rod seat moves {sag:.1f} mm',23,muted)
   def screen(v):
    ren.SetWorldPoint(*v,1);ren.WorldToDisplay();x,y,z=ren.GetDisplayPoint();return x,725-y
   x,y=screen([27.465,-5,-5.55-sag]);x0,y0=screen([27.465,-5,-5.55])
   a,b=screen([88,-8,-5.55])
   for dx in range(0,int(a-x0)+58,13):draw.line((x0+dx,y0+(b-y0)*dx/(a-x0),x0+dx+6,y0+(b-y0)*(dx+6)/(a-x0)),fill='#92a6b4',width=2)
   draw.line((x,y-95,x,y-17),fill=ink,width=5);draw.polygon([(x-10,y-25),(x+10,y-25),(x,y-6)],fill=ink)
   txt(x,y-122,f'{F:.1f} N',24,ink,1,'mm')
  draw.line((800,130,800,700),fill='#d9e3ea',width=2)
  txt(44,757,'von Mises stress (MPa)',23,ink,1)
  for dx in range(680):
   rgb=tuple(int(q*255) for q in color(dx/679)[:3]);draw.line((344+dx,747,344+dx,767),fill=rgb)
  for j in range(6):txt(344+136*j,790,str(j*10)+('+' if j==5 else ''),19,muted,0,'mm')
  if 2.9<=t<=4.1 or t>=6.5:txt(1556,757,('18' if t<5 else '36')+' kg payload + 2 kg bed',24,accent,1,'rm')
  draw.line((44,821,1556,821),fill='#d9e3ea',width=2)
  txt(44,856,'Solid ASA model   /   Dashed line shows unloaded position. Large deflections indicate excessive flex. Cracking and permanent set are excluded.',20,muted)
  return im
 fps=20
 with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1600x900','-r',str(fps),'-i','-','-an','-c:v','libx264','-threads','5','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','Rear-load-ramp.mp4'],stdin=subprocess.PIPE) as ff:
  for j in range(fps*9):
   im=frame(j/fps)
   if j in [0,70,144]:im.resize((960,540)).save(f'check{j}.png')
   ff.stdin.write(im.tobytes())
   if j%40==0:print(j,flush=True)
 win.Finalize()
record()
