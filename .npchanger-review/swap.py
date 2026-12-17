from render import *
import subprocess,os
def simple(x):return x*x*(3-2*x)
way=np.array([
[0,1,0,144],[.6,1,0,144],[1.65,0,-60,117],[2.15,0,-60,117],[3,0,-60,0],[3.75,0,-60,0],[4.58,0,-60,73],[5.4,0,-120,73],[6.25,0,-120,0],[7,0,-120,0],[8.,0,-120,109],[8.35,0,-120,109],[9.75,1,-28,140],[10.3,1,0,140],[11,1,0,140]
])
def values(t):
 i=np.where(t<=way[1:,0])[0][0]
 w=simple((t-way[i,0])/(way[i+1,0]-way[i,0]))
 p=way[i]*(1-w)+way[i+1]*w
 return p[1:]
def drawMotion(var):
 gg={'Head':part('head'),'Hose':air(0,0,True),'Structure':group(frame(var)),'Rail':part(var.lower())}
 for i,k in enumerate(codes):gg[k]=part(k);gg[k+' lines']=feed([0,0,0],'Lift',False,True)
 src=Path('render.py').read_text();txt='def context(gg,eye,pt,h,dim,hi=1,ao=False):\n'+src.split('ao=True):\n')[1].split(' win.Render()')[0].replace(' for key,g in gg.items():',' actors=defaultdict(list)\n for key,g in gg.items():').replace('ren.AddActor(a)','ren.AddActor(a);actors[key].append(a)')+' return win,ren,actors\n'
 ns=dict(globals());exec(txt,ns)
 w,h=1280,780;px=1
 win,ren,a=ns['context'](gg,[.74,-1,.43],[0,65,153],364,(w,h),px)
 ren.UseFXAAOn()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.ReadFrontBufferOff()
 def shift(k,p):
  for act in a[k]:act.SetPosition(*p)
 def picture(t):
  r,x,dy=values(t);y=64 if var=='Lift' else 32
  head=[x,y+dy,0]
  rack=[0,y if var=='Lift' else y-64*r,r*198 if var=='Lift' else 0]
  shift('Head',head);shift('Hose',head);shift('Rail',rack)
  for j,k in enumerate(codes):
   mounted=(t<3.38 and j==1) or (t>=6.58 and j==0)
   p=head if mounted else [tips[j],rack[1],rack[2]]
   shift(k,p);shift(k+' lines',p)
  cam=ren.GetActiveCamera()
  zoom=1-r
  target=np.array([-36*zoom,67 if var=='Lift' else 16,171-95*zoom if var=='Lift' else 80])
  eye=np.array([.35+.32*zoom,-1,.40+.08*zoom])
  cam.SetPosition(*(target+eye*780));cam.SetFocalPoint(*target);cam.SetParallelScale((425-105*zoom if var=='Lift' else 349-20*zoom)/2);ren.ResetCameraClippingRange()
  win.Render();f.Modified();f.Update();data=vtk_to_numpy(f.GetOutput().GetPointData().GetScalars()).reshape(h*px,w*px,3)
  return Image.fromarray(data[::-1]).resize((w,h),Image.Resampling.LANCZOS)
 fonts='/usr/share/fonts/Adwaita/'
 def font(s,mono=False):return ImageFont.truetype(fonts+('AdwaitaMono-Regular.ttf' if mono else 'AdwaitaSans-Regular.ttf'),s)
 F=font(30);f1=font(18,True);f2=font(21)
 def label(im,t):
  d=ImageDraw.Draw(im)
  a0=(0,'Present the rack') if t<1.92 else (1,'Return TZ-V6 v2 to bay 2') if t<3.75 else (2,'Withdraw, then move across') if t<5.4 else (3,'Seat the H2 cartridge in bay 1') if t<7 else (4,'Pull the H2 clear of the rack') if t<8.35 else (5,'Raise the rack' if var=='Lift' else 'Retract the rack')
  d.rectangle([0,h-79,w,h],fill='#1b252e')
  d.text((32,h-40),('A   FRONT LIFT' if var=='Lift' else 'B   FRONT SLIDE'),font=f1,anchor='lm',fill='#7ddbd1')
  d.text((255,h-40),a0[1],fill='#f4f6f6',font=F,anchor='lm')
  d.text((w-30,h-40),'Concept motion  /  Timing illustrative',font=f2,anchor='rm',fill='#c5ced4')
  d.rectangle([0,h-79,int(w*t/11),h-76],fill='#2db4a5')
  return im
 fps=20
 proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-s',f'{w}x{h}','-pix_fmt','rgb24','-r',str(fps),'-i','-','-c:v','libx264','-threads','3','-pix_fmt','yuv420p','-crf','16','-preset','fast','-movflags','+faststart','-an',var+'.mp4'],stdin=subprocess.PIPE)
 for j in range(fps*11+1):
  t=j/fps;im=picture(t)
  if j in [0,35,69,101,132,164,220]:
   im.save('frame'+var+str(j)+'.png')
   print(var,t,flush=True)
  im=label(im,t)
  if j%20==0:im.thumbnail if False else None
  proc.stdin.write(im.tobytes())
 proc.stdin.close();assert proc.wait()==0
 win.Finalize()
if __name__=='__main__':drawMotion(sys.argv[1])
