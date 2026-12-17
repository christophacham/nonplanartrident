from whole import *
from PIL import ImageFont
import json
Ink='#152e40';Mute='#496173';Teal='#007974';Gold='#9d5607';Red='#c22535'
# Timed segments. Use the measured contact samples in both directions.
pathX=48.
L=ph[-1,1]
motion=[('Approach from the right','Move along X until the original duct\nmeets the pad on the frame.',(11.,0.),52,9),
 ('Lower the screw','The last 11 mm of leftward travel\nlowers the screw into the gap.',(0.,0.),57,15),
 ('Press the lever','Hold X and move rearward. The screw\nstays down as the lever turns.',(0.,L),64,25),
 ('Release the lever','Move forward along the same line.\nKeep the screw down until the lever clears.',(0.,0.),64,11),
 ('Lift the screw','Move right. The spring pulls the slide\nup the diagonal guide.',(11.,0.),57,10),
 ('Leave the dock','The raised screw clears the toolhead\nas it travels back to the right.',(pathX,0.),52,13)]
def times():
 # mirrored kinematics and short pauses at the transition points
 q=[];first=np.array([pathX,0.]);count=-1
 for idx,(title,subtitle,point,n,hold) in enumerate(motion):
  end=np.array(point)
  for j in range(n+1):
   t=j/n;u=t*t*(3-2*t)
   x,y=(1-u)*first+u*end
   k=(sum(v[3] for v in motion[:idx])+j)
   k=min(k,2*sum(v[3]for v in motion[:3])-k)
   q.append((k,idx,t,tuple(map(float,state(float(x),float(y)))),hold if j==n else 1))
  first=end
 return q
frames=times()
def tubes(s):
 h,x,y,i=s
 return {**cables(x,y),('spring','AEBCCD'):wire(addSpring(h))}
def viewport(mode,dim,quality):
 main=mode=='main'
 g=geometry((0,0,0,0),mode)
 win=vtk.vtkRenderWindow();win.SetOffScreenRendering(True);win.SetSize(*[int(j*quality) for j in dim]);win.SetMultiSamples(0)
 r=vtk.vtkRenderer();win.AddRenderer(r)
 r.SetBackground(.829,.867,.894);r.SetBackground2(.971,.980,.983);r.GradientBackgroundOn()
 actors=[];moving={'spring','hose','lead','clip0','clip1'}
 for (n,col),m in g.items():
  dyna=n in moving
  if n.startswith('c/'):col='D99032'
  if n=='b/contact screw':col='1bc5b6'
  if n=='b/shuttle':col='bd1729'
  if n=='Lever':col='f43639'
  if n=='hose':col='b8bfbe'
  if n=='Head':col={'222833':'343e4c','333e49':'3a4858','df202c':'c71e29','424c59':'485462','222a32':'273547'}.get(col,col)
  if n in ['Gantry','Slide','Idler']:col={'df202c':'a42b35','222a32':'303a47','9baab8':'929ea6'}.get(col,col)
  pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices),deep=True))
  cells=vtk.vtkCellArray();cells.SetData(3,numpy_to_vtkIdTypeArray(np.ascontiguousarray(m.faces.ravel()),deep=True))
  pd=vtk.vtkPolyData();pd.SetPoints(pts);pd.SetPolys(cells)
  pd.GetPointData().SetNormals(numpy_to_vtk(np.ascontiguousarray(m.vertex_normals),deep=True))
  mp=vtk.vtkPolyDataMapper();mp.SetInputData(pd)
  actor=vtk.vtkActor();actor.SetMapper(mp);r.AddActor(actor)
  p=actor.GetProperty();p.SetColor(*[j/255 for j in bytes.fromhex(col)])
  metal=col.lower() in ('88929e','aebccd','a6b3bd','a28060','cc9648','667685','505e6c','1bc5b6','929ea6')
  p.SetSpecular(.32 if metal else .115);p.SetSpecularPower(42 if metal else 28)
  p.SetInterpolationToPhong();p.SetAmbient(.27);p.SetDiffuse(.80)
  actors.append((n,col,pd,actor))
 light=vtk.vtkLightKit();light.SetKeyLightIntensity(1.09);light.SetKeyLightAzimuth(-42);light.SetKeyLightElevation(43);light.SetKeyToFillRatio(2.4);light.SetKeyToHeadRatio(5.8);light.SetKeyToBackRatio(1.95);light.AddLightsToRenderer(r)
 r.SetUseSSAO(False);r.SetSSAOKernelSize(22);r.SetSSAORadius(2.65 if main else 1.3);r.SetSSAOBias(.08 if main else .04);r.SetSSAOBlur(True)
 r.UseFXAAOn()
 cam=r.GetActiveCamera();cam.ParallelProjectionOn();cam.SetViewUp(0,0,1)
 eye=np.array([.46,-1.,.26] if main else [1.,.075,-.044])
 pt=np.array([56,40,93.] if main else [26.,24.,107.0])
 ht=219 if main else 81
 cam.SetPosition(*(pt+eye*450));cam.SetFocalPoint(*pt);cam.SetParallelScale(ht/2)
 capture=vtk.vtkWindowToImageFilter();capture.SetInput(win);capture.ReadFrontBufferOff();capture.ShouldRerenderOff()
 def snap(s,dyn):
  h,x,y,i=s
  for n,c,pd,a in actors:
   if n in moving:
    obj=dyn[n]
    pd.GetPoints().SetData(numpy_to_vtk(np.ascontiguousarray(obj.vertices),deep=True));pd.GetPointData().SetNormals(numpy_to_vtk(np.ascontiguousarray(obj.vertex_normals),deep=True));pd.Modified()
   elif n not in ['Post','Idler'] and not n.startswith('a/'):
    M=vtk.vtkMatrix4x4();M.DeepCopy((transform(n,*s)@np.linalg.inv(transform(n,0,0,0,0))).ravel());a.SetUserMatrix(M)
  r.ResetCameraClippingRange();win.Render();capture.Modified();capture.Update();buf=capture.GetOutput();w,h=win.GetSize();ar=vtk_to_numpy(buf.GetPointData().GetScalars()).reshape(h,w,3)
  return Image.fromarray(ar[::-1]).resize(dim,Image.Resampling.LANCZOS)
 return snap
@lru_cache(None)
def font(sz,weight='SemiBold'):return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+weight+'.ttf',sz)
def compose(left,right,j,t,s):
 h,x,y,a=s
 img=Image.new('RGB',(1920,1080),'#f8fafb')
 d=ImageDraw.Draw(img)
 def label(pt,msg,sz=28,color=Ink,b='SemiBold',anc='la'):
  d.text(pt,msg,font=font(sz,b),fill=color,anchor=anc)
 label((40,23),'TRIDENT  250     /     DOWNDRAFT',22,Mute,'Bold')
 label((1875,23),'39C     /     M3 OPTION',22,Mute,'Bold','ra')
 img.paste(left,(36,79));img.paste(right,(1110,79))
 # Identity labels for the two simultaneous views
 def tag(x,text):
  d.rounded_rectangle([x,97,x+d.textlength(text,font=font(21))+32,138],8,fill='#f9fbfc')
  label((x+16,102),text,21)
 tag(56,'Full toolhead');tag(1131,'Side cutaway')
 d.rectangle((36,1003,1086,1006),fill='#cdd9de')
 label((37,1020),'Drop',23,Mute)
 label((153,1010),f'{11-h:.1f} mm',34,Teal,'Bold')
 label((378,1020),'Rearward',23,Mute)
 label((510,1010),f'{y:.1f} mm',34,Ink,'Bold')
 label((789,1020),'Lever',23,Mute)
 label((872,1010),f'{a:.1f}°',34,Red,'Bold')
 for xx,color,txt in [(1112,'#da8f30','Existing duct'),(1430,'#04a99d','M3'),(1584,'#cc2531','Slide and lever')]:
  d.ellipse((xx,711,xx+20,731),fill=color)
  label((xx+34,702),txt,24,Mute)
 for k in range(6):
  x0=1110+130*k;d.rounded_rectangle((x0,776,x0+120,783),3,fill=Teal if k<j else '#cedae0')
  if j==k:d.rounded_rectangle((x0,776,x0+max(6,int(120*t)),783),3,fill=Teal)
 label((1110,812),f'{j+1:02d}',44,Teal,'Bold')
 label((1194,812),motion[j][0],43,Ink,'Bold')
 d.multiline_text((1110,905),motion[j][1],font=font(33,'Regular'),fill=Ink,spacing=9)
 label((1110,1022),'CAD motion study    /    Front-left corner',21,Mute)
 return img
def renderposes(target='checks',q=1.55):
 start=time.time();left=viewport('main',(1050,908),q);right=viewport('detail',(774,598),q)
 use=[0,52,81,109,145,173] if target=='checks' else range(174)
 for k in use:
  key,j,t,s,repeats=frames[k if k<=52 else k+1 if k<=109 else k+2]
  assert key==k
  dyn={n:m for (n,c),m in tubes(s).items()}
  l=left(s,dyn);r=right(s,dyn)
  if target=='checks':
   im=compose(l,r,j,t,s);im.save(tmp/f'check{k}.png');im.thumbnail((1000,620));im.save(tmp/f'sm{k}.png')
  else:
   l.save(tmp/f'L{k}.png',compress_level=1);r.save(tmp/f'R{k}.png',compress_level=1)
  if k%10==0 or target=='checks':print(k,round(time.time()-start,2),s,flush=True)
if __name__=='__main__':renderposes(sys.argv[1],float(sys.argv[2]))
