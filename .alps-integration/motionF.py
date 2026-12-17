from scene import *
from display import wires,air
import math
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
import render as rr
def h():return group([v for v in recv() if 'Swing latch' not in v[0]])
def supports():return group(loadmesh('rack','frame'))
def rack():return group(loadmesh('rack','moving'))
def lighttool():return group(active(),3200)

import subprocess
def key(t,pts):
 t=np.clip(t,pts[0][0],pts[-1][0])
 for a,b in zip(pts,pts[1:]):
  if t<=b[0]:
   u=(t-a[0])/(b[0]-a[0]);s=u*u*(3-2*u)
   return (1-s)*np.array(a[1:])+s*np.array(b[1:])
way=[[0,198,0,153.251,0],[.65,198,0,153.251,0],[2.35,0,0,169,0],[2.7,0,0,169,0],[3.85,0,0,64,0],[4.4,0,0,64,0],[5.27,0,0,137,0],[6.1,0,-60,137,0],[6.92,0,-60,64,0],[7.55,0,-60,64,0],[8.4,0,-60,78,0],[9.25,0,-60,169,0],[9.5,0,-60,169,0],[11.25,198,-60,169,0],[12.15,198,0,156,0],[13.4,198,0,156,58.7],[14.6,198,0,156,62.95],[15.1,198,0,156,62.95],[15.7,198,0,156,58.7],[16,198,0,156,58.7]]
cams=[[0,.45,-1,.42,0,96,189,573],[1,.45,-1,.42,0,96,189,573],[2.7,.62,-1,.42,0,70,88,318],[4,.62,-1,.42,0,70,88,318],[5.6,.95,-1,.49,-32,86,79,257],[7,1.3,-1,.35,-55,74,71,190],[8.4,1.3,-1,.35,-55,74,71,190],[9.7,.53,-1,.34,0,72,124,387],[11.25,.53,-1,.34,0,92,196,581],[12.85,.54,-1,.16,0,154,53,160],[13.45,.54,-1,.16,0,154,53,160],[14.48,.29,-1,.012,0,156,6.5,35],[16,.29,-1,.012,0,156,6.5,35]]
def make():
 gg={'Head':h(),'Hose':air(0,0,True),'Support':supports(),'Lift':rack(),'Bed':bed()}
 gg['left']=group([v for v in recv() if v[0]=='Swing latch L'])
 gg['right']=group([v for v in recv() if v[0]=='Swing latch R'])
 for j,x in enumerate(tips):
  gg[str(j)]=lighttool()
  gg['line'+str(j)]=wires(j,[x,64,0])
 src=Path('../.alps-lift/render.py').read_text();txt='def context(gg,eye,pt,h,dim,hi=1,ao=False):\n'+src.split('ao=True):\n')[1].split(' win.Render()')[0].replace(' for key,g in gg.items():',' actors=defaultdict(list)\n for key,g in gg.items():').replace('ren.AddActor(a)','ren.AddActor(a);actors[key].append(a)')+' return win,ren,actors\n'
 ns=dict(globals());exec(txt,ns)
 w,hh=1280,780
 win,ren,a=ns['context'](gg,[.4,-1,.4],[0,82,160],496,(w,hh))
 cap=vtk.vtkWindowToImageFilter();cap.SetInput(win);cap.ReadFrontBufferOff()
 def place(k,xyz):
  for obj in a[k]:obj.SetPosition(*xyz)
 def draw(t):
  z,x,y,bz=key(t,way);pos=[x,y,0]
  place('Head',pos);place('Hose',pos);place('Lift',[0,64,z]);place('Bed',[0,0,bz])
  # During the supported handoff the two jaws swing clear.
  ang=key(t,[[0,0],[3.86,0],[4.37,11.6],[6.94,11.6],[7.5,0],[16,0]])[0]
  for k,side in [('left',-1),('right',1)]:
   for jaw in a[k]:
    jaw.SetOrigin(side*19.35,19.7,0);jaw.SetPosition(*pos);jaw.SetOrientation(0,0,side*ang)
  for j in range(5):
   active=(t<4.13 and j==2) or (t>=7.2 and j==1)
   p=pos if active else [tips[j],64,z]
   place(str(j),p)
   stalk=wires(j,p,active)
   for obj,g in zip(a['line'+str(j)],stalk.values()):
    poly=obj.GetMapper().GetInput()
    poly.GetPoints().SetData(numpy_to_vtk(np.ascontiguousarray(g.vertices),deep=True))
    poly.GetPointData().SetNormals(numpy_to_vtk(np.ascontiguousarray(g.vertex_normals),deep=True));poly.Modified()
  s=key(t,cams);eye=s[:3];cen=s[3:6];cam=ren.GetActiveCamera();cam.SetPosition(*(cen+eye*1050));cam.SetFocalPoint(*cen);cam.SetParallelScale(s[-1]/2);ren.ResetCameraClippingRange()
  win.Render();cap.Modified();cap.Update()
  data=vtk_to_numpy(cap.GetOutput().GetPointData().GetScalars()).reshape(hh,w,3)
  im=Image.fromarray(data[::-1])
  txt='Lower the front lift' if t<2.65 else 'Return the active ALPS tool' if t<4.4 else 'Release and withdraw' if t<5.65 else 'Seat and lock the next tool' if t<7.5 else 'Wipe with the probe disabled' if t<9.35 else 'Raise and verify the rack' if t<11.82 else 'Approach the clean nozzle' if t<14.23 else 'Sense contact and retract'
  d=ImageDraw.Draw(im)
  d.rectangle([0,hh-70,w,hh],fill='#1b252e')
  d.text((29,hh-36),'ALPS   /   F',font=f1,anchor='lm',fill='#7ddbd1')
  d.text((246,hh-36),txt,fill='#f4f6f6',font=f2,anchor='lm')
  d.text((w-26,hh-36),'Concept motion  /  Hose shortened',font=f3,anchor='rm',fill='#c5ced4')
  d.rectangle([0,hh-70,int(w*t/16),hh-67],fill='#2db4a5')
  if t>=12.6:
   gap=max(0,62.95-bz)
   d.rounded_rectangle((32,26,345,108),radius=13,fill='#192631')
   d.text((49,48),'MODELLED VERTICAL GAP',font=f3,fill='#a3bac4',anchor='lm')
   d.text((49,81),'Contact' if gap<.001 else f'{gap:0.2f} mm',font=f2,fill='#75e2d6',anchor='lm')
  if t<2.4 or 9.5<t<11.8:
   d.rounded_rectangle((32,26,241,108),radius=13,fill='#192631')
   d.text((49,48),'LIFT HEIGHT',font=f3,fill='#a3bac4',anchor='lm')
   d.text((49,81),f'{z:0.0f} mm',font=f2,fill='#75e2d6',anchor='lm')
  return im
 fonts='/usr/share/fonts/Adwaita/'
 f1=ImageFont.truetype(fonts+'AdwaitaMono-Bold.ttf',22);f2=ImageFont.truetype(fonts+'AdwaitaSans-Regular.ttf',29);f3=ImageFont.truetype(fonts+'AdwaitaSans-Regular.ttf',20)
 if 'test' in sys.argv:
  m=Image.new('RGB',(4*354,3*218),'white')
  for i,t in enumerate([0,1.7,3.9,5.55,6.65,7.4,8.4,10.1,11.5,13.3,14.8,15.9]):
   im=draw(t);im.thumbnail((352,216));m.paste(im,(i%4*354,i//4*218))
  m.save('check.png')
 else:
  fps=20
  proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-s',f'{w}x{hh}','-pix_fmt','rgb24','-r',str(fps),'-i','-','-c:v','libx264','-threads','4','-pix_fmt','yuv420p','-crf','16','-preset','fast','-movflags','+faststart','-an',str(out/'ALPS F - transfer and probe.mp4')],stdin=subprocess.PIPE)
  for j in range(fps*16):
   im=draw(j/fps)
   if j%40==0:print(j,flush=True)
   proc.stdin.write(im.tobytes())
  proc.stdin.close();assert proc.wait()==0
 win.Finalize()
if __name__=='__main__':make()
