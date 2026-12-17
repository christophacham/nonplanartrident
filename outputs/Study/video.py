import os
import vtk
from vtk.util import numpy_support as vn
from geometry import *
from PIL import Image, ImageDraw, ImageFont
import subprocess,sys
import trimesh as tm
import pickle
def data():
 if Path('rendercache').exists():return pickle.load(open('rendercache','rb'))
 group={}
 def push(g,G,col):
  v,f=g.tessellate(.07,.24)
  group.setdefault((G,col),[]).append(tm.Trimesh([i.toTuple() for i in v],f,process=False))
 b=cq.importers.importStep('v21.step').val().Solids()
 R,t,db=shift(0,0);T=R@np.array([195.,155.8,-261.285])+t-[195.,155.8,-261.285]
 for i,g in enumerate(b):
  g=g.rotate((0,0,0),(1,0,0),-90).translate((195,-155.8,362.45))
  if i<16:
   g=rotate3(g,R,T);k=0;col=['#718997','#96a7b2','#313e4b','#c2d2da','#9e4044','#ccd4d9','#8295a0','#aeb8c1','#9aadb6','#a84130'][i] if i<10 else ('#e1e7e6' if i%2==0 else '#e58725')
  else:
   j,l=divmod(i-16,37);g=g.translate((0,0,db[j,2]));k=j+1
   col={0:'#335773',1:'#c3ced4',2:'#c3ced4',3:'#53c5b2',4:'#53c5b2',5:'#258477',6:'#de8927'}.get(l,'#536273' if l>26 or l%2 else '#e9ac48')
  push(g,k,col)
 q=source()
 for i in range(70,79):
  g=q[i].translate((-195.,-155.8,362.45))
  if i in (71,72,75):
   B=g.BoundingBox();p=B.center;g=tube(p.x,p.y,B.zmin,B.zmax,4)
  push(g,4,'#374354' if i in (70,73,74) else '#8a9ba7')
 group={key:tm.util.concatenate(val) for key,val in group.items()}
 pickle.dump(group,open('rendercache','wb'))
 return group
if __name__=='__main__':
 group=data()
 print('meshes',sum(len(t.faces) for t in group.values()),flush=True)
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
def render():
 win=vtk.vtkEGLRenderWindow();win.SetOffScreenRendering(1);win.SetSize(820,600);win.SetMultiSamples(4)
 ren=vtk.vtkRenderer();win.AddRenderer(ren);ren.SetBackground(rgb('#edf2f4'))
 actors=[]
 for (g,col),mesh in group.items():
  ac=actor(mesh,col);ren.AddActor(ac);actors.append((g,ac))
 payload=actor(tm.creation.icosphere(radius=8), '#df6039');ren.AddActor(payload)
 post=actor(tm.creation.cylinder(radius=1.4,height=100,sections=12),'#dd6b40');ren.AddActor(post)
 cam=ren.GetActiveCamera();cam.SetPosition(410,-1030,400);cam.SetViewUp(0,0,1);cam.SetFocalPoint(0,0,30);cam.ParallelProjectionOn();cam.SetParallelScale(250);ren.ResetCameraClippingRange()
 snap=vtk.vtkWindowToImageFilter();snap.SetInput(win);snap.ReadFrontBufferOff();snap.ShouldRerenderOff()
 navy='#112e42';teal='#04776f';red='#b84026';ink='#20384a';muted='#516775'
 def stage(t):
  ramp=lambda x:(1-cos(np.clip(x,0,1)*np.pi))*.5
  if t<12:
   return 30*(ramp(t/2.5)-ramp((t-9)/2.5)),360*ramp((t-2.5)/6.5),0
  return 30*(ramp((t-12)/5)-ramp((t-21)/4)),30,100
 def tx(a):return ('+' if a>=.005 else '')+f'{a:.2f}'
 def frame(t):
  angle,d,q=stage(t); R,p,b=pose(angle,d);p=p+85*R[:,1]-[195,155.8,-261.285]
  db=b-bflat; slides=(db[:,:2]*DIR).sum(1)
  def put(ac,rot,offset):
   mm=np.eye(4);mm[:3,:3]=rot;mm[:3,3]=offset
   H=vtk.vtkMatrix4x4();H.DeepCopy(mm.ravel());ac.SetUserMatrix(H)
  for j,ac in actors:
   if j==0:put(ac,R,p)
   elif j<=3:put(ac,np.eye(3),(0,0,db[j-1,2]))
  for target,z in [(payload,145.7),(post,95.7)]:put(target,R,p+R@np.array([q,q,z]))
  win.Render();snap.Modified();snap.Update()
  data=vn.vtk_to_numpy(snap.GetOutput().GetPointData().GetScalars()).reshape(600,820,3)[::-1]
  im=Image.new('RGB',(1280,720),'#ffffff');im.paste(Image.fromarray(data),(0,81))
  draw=ImageDraw.Draw(im)
  def text(x,y,label,size=20,col=ink,bold=False,anchor='lm'):
   draw.text((x,y),label,font=font(size,bold),fill=col,anchor=anchor)
  draw.rectangle([0,0,1280,80],fill=navy)
  text(32,39,'TRIDENT 250    /    BED MOTION',26,'#f3fafa',True)
  text(1245,39,'01    Centred load' if q==0 else '02    Rear-right load',23,'#8ce1d3',True,'rm')
  text(25,110,'CAD pose   /   gravity model',17,muted,True)
  text(25,650,'Orange marker = 1 kg print CG, 100 mm above bed',17,muted)
  text(850,124,'TILT',16,muted,True);text(1055,124,'LOW SIDE',16,muted,True)
  text(850,168,f'{angle:.1f}°',36,navy,True);text(1055,168,f'{d:.0f}°',36,navy,True)
  text(850,211,'0° right     90° rear     180° left',17,muted)
  text(850,273,'MOUNT',15,muted,True);text(1100,273,'Z  (mm)',15,muted,True,'rm');text(1244,273,'SLIDE  (mm)',15,muted,True,'rm')
  for i in range(3):
   y=315+i*50;draw.line((850,y-25,1244,y-25),fill='#d2dcdf',width=1)
   text(850,y,LABELS[i],20,ink);text(1100,y,tx(db[i,2]),21,ink,True,'rm');text(1244,y,tx(slides[i]),21,teal,True,'rm')
  dx=(q+227.7*np.tan(radians(angle))*cos(radians(d)))/3
  dy=(q+227.7*np.tan(radians(angle))*sin(radians(d)))/3
  rear=(dy+85)/205
  n=np.array([(1-rear-dx/120)/2,(1-rear+dx/120)/2,rear])*29.43+1.05
  nn=n.min()
  text(850,472,'LOWEST CONTACT MARGIN',16,muted,True)
  text(850,520,tx(nn)+' N',37,red if nn<=0 else teal,True)
  text(850,566,('Lift predicted' if nn<=0 else 'Contact predicted')+'  /  '+LABELS[n.argmin()],19,red if nn<=0 else teal,True)
  text(850,611,'2 kg bed   /   1.05 N pull per ball',17,muted)
  text(850,644,'CG offsets   X '+str(q)+' mm   Y '+str(q)+' mm',17,muted)
  draw.rectangle((0,680,1280,720),fill=navy)
  text(27,699,'Prescribed motion continues after lift-off. Nozzle, print clearance and cables are excluded.',17,'#eef6f8')
  draw.rectangle((0,676,round(1280*t/25),680),fill='#12a695')
  return im
 for k in [0,5,17]:
  frame(k).save('view'+str(k)+'.png')
 if '--test' in sys.argv:return
 f=24
 with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',str(f),'-i','-','-an','-c:v','libx264','-threads','5','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','04 Motion and lift.mp4'],stdin=subprocess.PIPE) as ff:
  for k in range(f*25):
   ff.stdin.write(frame(k/f).tobytes())
   if k%100==0:print(k,flush=True)
 win.Finalize()
render()
