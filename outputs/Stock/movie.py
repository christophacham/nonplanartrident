from export import *
import vtk
from vtk.util import numpy_support as vn
import trimesh as tm
from PIL import Image,ImageDraw,ImageFont
import subprocess
from functools import lru_cache
def rgb(h):return [int(h[i:i+2],16)/255 for i in (1,3,5)]
@lru_cache(None)
def font(size,bold):
 return ImageFont.truetype('/usr/share/fonts/noto/NotoSans-'+('Bold' if bold else 'Regular')+'.ttf',size)
def actor(m,col):
 pts=vtk.vtkPoints();pts.SetData(vn.numpy_to_vtk(np.asarray(m.vertices,dtype='float32'),deep=True))
 tr=vtk.vtkCellArray();tr.SetData(3,vn.numpy_to_vtkIdTypeArray(m.faces.flatten(),deep=True))
 a=vtk.vtkPolyData();a.SetPoints(pts);a.SetPolys(tr)
 norm=vtk.vtkPolyDataNormals();norm.SetInputData(a);norm.SetFeatureAngle(43);norm.SplittingOn();norm.Update()
 mp=vtk.vtkPolyDataMapper();mp.SetInputData(norm.GetOutput());ac=vtk.vtkActor();ac.SetMapper(mp)
 pr=ac.GetProperty();pr.SetColor(rgb(col));pr.SetAmbient(.28);pr.SetDiffuse(.73);pr.SetSpecular(.19);pr.SetSpecularPower(28)
 return ac
win=vtk.vtkEGLRenderWindow();win.SetOffScreenRendering(1);win.SetSize(1000,720);win.SetMultiSamples(4)
ren=vtk.vtkRenderer();win.AddRenderer(ren);ren.SetBackground(rgb('#eef3f6'))
L=group()
actors=[]
for j,l in enumerate(L+[L[-1],L[-1]]):
 for col in colors:
  a=[asmesh(g) for n,g,c in l if c==col]
  if not a: continue
  g=actor(merge(a),colors[col]);ren.AddActor(g);actors.append((j,g))
for i in range(3):
 x,y=NUT[i]; q=BLOC[i]
 for g,c in [(tube(x,y,-94,204,4),'#9ba9b6'),(box(q[0]-4.5,q[0]+4.5,q[1]+(3.5 if i==2 else -10),q[1]+(10 if i==2 else -3.5),-82,217),'#748895')]:
  ren.AddActor(actor(asmesh(g),c))
cam=ren.GetActiveCamera();cam.SetPosition(385,-1060,-520);cam.SetViewUp(0,0,1);cam.SetFocalPoint(0,15,46);cam.ParallelProjectionOn();cam.SetParallelScale(194);ren.ResetCameraClippingRange()
snap=vtk.vtkWindowToImageFilter();snap.SetInput(win);snap.ReadFrontBufferOff();snap.ShouldRerenderOff()
def frame(t):
 rise=lambda x:.5*(1-np.cos(np.pi*np.clip(x,0,1)))
 a=30*(rise(t/2)-rise((t-10)/2));d=270+360*rise((t-2)/8)
 R,O,Z,S=[l[0] for l in solve(P,D,[a],[d])]
 for j,ac in actors:
  m=np.eye(4)
  if j==0:m[:3,:3]=R;m[:3,3]=O+[0,0,LEVEL]
  elif j<=3:m[2,3]=Z[j-1]+LEVEL
  else:
   k=j-4;m[:3,3]=np.r_[P[k],Z[k]+LEVEL];m[:3,:3]=R@Rot.from_rotvec([0.,0.,atan2(D[k,1],D[k,0])]).as_matrix()
  mat=vtk.vtkMatrix4x4();mat.DeepCopy(m.ravel());ac.SetUserMatrix(mat)
 ren.ResetCameraClippingRange();win.Render();snap.Modified();snap.Update()
 b=vn.vtk_to_numpy(snap.GetOutput().GetPointData().GetScalars()).reshape(720,1000,3)[::-1]
 im=Image.new('RGB',(1440,810),'#ffffff');im.paste(Image.fromarray(b),(0,90))
 draw=ImageDraw.Draw(im)
 navy='#163247';gray='#52677b';teal='#08746d'
 def text(x,y,s,size=21,col=navy,bold=False,anc='lm'):draw.text((x,y),s,font=font(size,bold),fill=col,anchor=anc)
 draw.rectangle((0,0,1440,89),fill=navy)
 text(34,43,'TRIDENT 250    /    Stock T-frame 260 mm',30,'white',True);text(1406,43,'Underside view     •     CAD motion study',21,'#98e4d8',True,'rm')
 text(1032,146,'TILT',17,gray,True);text(1230,146,'LOW SIDE',17,gray,True);text(1032,196,f'{a:.1f}°',40,navy,True);text(1230,196,f'{d%360:.0f}°',40,navy,True)
 text(1032,255,'0° right    /    90° rear    /    180° left',18,gray)
 for x,s in [(1032,'MOUNT'),(1270,'LIFT'),(1407,'SLIDE')]:text(x,323,s,17,gray,True,'lm' if x==1032 else 'rm')
 for i,n in enumerate(['Front left','Front right','Rear']):
  y=381+58*i;draw.line((1032,y-29,1407,y-29),fill='#c6d3db',width=2)
  text(1032,y,n,21,navy);text(1270,y,f'{Z[i]:+.1f}',23,navy,True,'rm');text(1407,y,f'{S[i]:+.1f}',23,teal,True,'rm')
 text(1032,553,'Millimetres from the level pose',18,gray)
 text(1032,614,'The arms move vertically.',21,navy,True);text(1032,646,'The blocks slide on the bed.',21,teal,True)
 text(1032,728,'Unloaded geometry only',18,gray,True);text(1032,759,'No toolhead, cables or print shown',17,gray)
 draw.rectangle((0,804,t*120+1,810),fill='#13958a')
 return im
for k in [0,2,6]:frame(k).save('View%d.png'%k)
with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1440x810','-r','24','-i','-','-an','-c:v','libx264','-threads','6','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','Stock T motion.mp4'],stdin=subprocess.PIPE) as ff:
 for k in range(288):ff.stdin.write(frame(k/24).tobytes())
win.Finalize()
