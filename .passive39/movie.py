from sceneP import *
from functools import lru_cache
import subprocess,io,base64,json
@lru_cache(None)
def facefont(n,b='SemiBold'):return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+b+'.ttf',n)
def camera(dims,eye,pt,ht,g,quality=2):
 w=vtk.vtkRenderWindow();w.SetOffScreenRendering(True);w.SetSize(dims[0]*quality,dims[1]*quality)
 w.SetMultiSamples(0)
 r=vtk.vtkRenderer();w.AddRenderer(r);r.SetBackground(.865,.9,.932);r.SetBackground2(.968,.978,.987);r.GradientBackgroundOn()
 actors=[]
 for (tag,c),m in g.items():
  pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices),deep=True))
  cc=vtk.vtkCellArray();cc.SetData(3,numpy_to_vtkIdTypeArray(m.faces.ravel(),deep=True))
  b=vtk.vtkPolyData();b.SetPoints(pts);b.SetPolys(cc);b.GetPointData().SetNormals(numpy_to_vtk(np.ascontiguousarray(m.vertex_normals),deep=True))
  mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(b);a=vtk.vtkActor();a.SetMapper(mapper)
  p=a.GetProperty();p.SetColor(*[j/255 for j in bytes.fromhex(c)]);p.SetSpecular(.15);p.SetSpecularPower(32);p.SetInterpolationToPhong();p.SetAmbient(.31);p.SetDiffuse(.83)
  r.AddActor(a);actors.append((tag,a))
 light=vtk.vtkLightKit();light.SetKeyLightIntensity(1.03);light.SetKeyLightAzimuth(-29);light.SetKeyLightElevation(48);light.SetKeyToFillRatio(2.1);light.SetKeyToHeadRatio(5);light.SetKeyToBackRatio(2.1);light.AddLightsToRenderer(r)
 r.UseFXAAOn()
 cam=r.GetActiveCamera();cam.ParallelProjectionOn();pt=np.array(pt)
 cam.SetPosition(*(pt+np.array(eye)*380));cam.SetFocalPoint(*pt);cam.SetViewUp(0,0,1);cam.SetParallelScale(ht/2);r.ResetCameraClippingRange()
 capture=vtk.vtkWindowToImageFilter();capture.SetInput(w);capture.ReadFrontBufferOff()
 def snap(h,x,y,i):
  for tag,a in actors:
   tr=np.eye(4)
   if tag=='spring':
    vs=wire(addSpring(h));pd=a.GetMapper().GetInput();pd.GetPoints().SetData(numpy_to_vtk(np.ascontiguousarray(vs.vertices),deep=True));pd.GetPointData().SetNormals(numpy_to_vtk(np.ascontiguousarray(vs.vertex_normals),deep=True));pd.Modified();continue
   if tag.startswith('b/'):tr=T(slide(h))
   if tag.startswith('c/') or tag in ('Head','Caddy','Lever'):tr=T([x,y,0])
   if tag=='Lever':tr=tr@T(delta)@S.rot(i)@T(-delta)
   if tag=='Caddy':tr=tr@T([0,10*sin(radians(i))+1.744*(1-cos(radians(i))),0])
   mat=vtk.vtkMatrix4x4();mat.DeepCopy(tr.ravel());a.SetUserMatrix(mat)
  r.ResetCameraClippingRange();w.Render();capture.Modified();capture.Update();buf=capture.GetOutput();v=vtk_to_numpy(buf.GetPointData().GetScalars()).reshape(dims[1]*quality,dims[0]*quality,3)
  return Image.fromarray(v[::-1]).resize(dims,Image.Resampling.LANCZOS)
 return snap
ph=np.loadtxt(out.parent/'Crossbow C unified'/'Contact.csv',delimiter=',',skiprows=1,usecols=(1,2))
def pose(x=0,y=0):return min(13,x),x,y,float(np.interp(y,ph[:,1],ph[:,0]))
def scene():
 g=center(0,0,0,0)
 return {k:m for k,m in g.items() if k[0] not in ('Post','Idler','Head','Caddy')}
def section(k):
 from shapely.geometry import Polygon
 g=head[k].section([0,0,1],[0,0,85.25]);p=max((Polygon(v[:,:2])for v in g.discrete if len(v)>3),key=lambda o:o.area)
 return np.array(p.simplify(.035).exterior.coords)
arm2,duct,body2=map(section,('H50','sideL','H34'))
from shapely.geometry import Polygon
from shapely.ops import unary_union
armmesh=unary_union([Polygon(w[:,:2]).buffer(0) for w in head["H50"].triangles if abs(np.linalg.det(w[1:,:2]-w[0,:2]))>1e-9])
if armmesh.geom_type=="MultiPolygon":armmesh=max(armmesh.geoms,key=lambda m:m.area)
arm2=np.array(armmesh.simplify(.025).exterior.coords)
print("lever outline",armmesh.bounds,armmesh.area,flush=True)
ink='#122f42';mute='#486479';teal='#017366';redx='#c92434';gold='#aa5806'
def plot(dims,h,x,y,angle):
 w,hh=dims;im=Image.new('RGB',(w*2,hh*2),'#eef3f6');dr=ImageDraw.Draw(im)
 k=w*2/64
 def loc(a,b):return ((a-11)*k,hh+(25-b)*k)
 def xy(arr):return [loc(a,b) for a,b in arr]
 def text(a,b,t,size=16,c=ink,anchor='mm'):dr.text(loc(a,b),t,font=facefont(2*size),fill=c,anchor=anchor)
 for a in range(10,80,5):dr.line([loc(a,-25),loc(a,65)],fill='#e1e9ef',width=1)
 for b in range(-25,65,5):dr.line([loc(10,b),loc(77,b)],fill='#e1e9ef',width=1)
 for shape,c in [(duct,'#3e5161'),(body2,'#b0c0cd')]:
  dr.polygon(xy(shape+[x,y]),c)
 P=delta[:2]+S.pivot[:2];a=radians(angle)
 lever=(arm2-P)@np.array([[cos(a),sin(a)],[-sin(a),cos(a)]])+P+[x,y]
 dr.polygon(xy(lever),redx)
 def disk(a,b,r,fill,line,width=4):dr.ellipse([loc(a-r,b+r),loc(a+r,b-r)],fill,outline=line,width=width)
 tip=pinCX+h
 if h>5.1:
  disk(tip,pinCY,1.52,None,teal,3)
 else:disk(tip,pinCY,1.52,'#55ddc3','#004c41',4)
 disk(P[0]+x,P[1]+y,1.65,'#e1e9ef',ink)
 disk(P[0]+x,P[1]+y,.35,ink,ink)
 txt='Pin above lever' if h>5.1 else 'Pin at lever height'
 dr.line([loc(tip-1.55,pinCY),loc(tip-6,pinCY),loc(17,14.7),loc(14,14.7)],fill=teal,width=3)
 text(14,12.2,txt,16,teal,'lm')
 if x<=13.1:text(28+x,38.2+y,'CPAP',15,'white')
 if x<9:text(P[0]+x-2.9,P[1]+y-6.7,'Pivot',16,ink,'lm')
 return im.resize(dims,Image.Resampling.LANCZOS)
def build(prev):
 G=scene();left=camera((764,570),[-.37,1,.22],[26,16,111],87,G)
 def frame(j,x,y):
  h,x,y,i=pose(x,y)
  img=Image.new('RGB',(1500,856),'#f9fbfc');d=ImageDraw.Draw(img)
  def text(x,y,s,w,c=ink,b='SemiBold',anchor='la'):d.text((x,y),s,font=facefont(w,b),fill=c,anchor=anchor)
  text(34,17,'TRIDENT  250     /     39   PASSIVE CROSSBOW',18,mute,'Bold')
  text(1465,17,'Motion study     •     CAD dimensions',18,mute,'Regular','ra')
  text(33,51,stages[j][0],38)
  text(35,118,'Drive from the rear   ·   Toolhead hidden',20,mute)
  text(821,118,'Top view of the cutter lever',20,mute)
  img.paste(left(h,x,y,i),(33,157));img.paste(plot((646,570),h,x,y,i),(821,157))
  text(34,744,stages[j][1],23)
  for start,msg,c in [(34,'Pin drop   %4.1f mm'%(13-h),teal),(420,'Rearward   %4.2f mm'%y,ink),(825,'Lever   %4.1f°'%i,redx),(1160,'Head contact face',gold)]:
   if start==1160:d.rounded_rectangle([start,801,start+22,823],4,fill='#ec9b27');start+=35
   text(start,795,msg,21,c)
  return img
 if prev:
  for j in (0,2,3):
   im=frame(j,*stages[j][2]);im.thumbnail((850,550));im.save(here/('try'+str(j)+'.png'))
  return
 emit(frame)
stages=[
 ('1   Approach from the right','Enter the reserved corner on a straight line. The pin is above the lever.',(13,0),12),
 ('2   Move left to lower the pin','The gold face pushes the roller. The diagonal guide moves the pin left with the head and down into the gap.',(0,0),26),
 ('3   Hold X and move rearward','The roller stays against the flat face as the lever moves into contact with the pin.',(0,ph[0,1]),10),
 ('4   Press the lever','The slide bears against its guide. The original lever turns forward as the head moves back.',(0,ph[-1,1]),24),
 ('5   Release before lifting','Come forward along the same line until the lever clears the pin. Keep X fixed.',(0,0),22),
 ('6   Exit to the right','The spring pulls the slide up the guide. Check for full return before leaving the dock.',(21,0),30)]
def emit(frame):
 pipe=subprocess.Popen(['ffmpeg','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1500x856','-r','18','-i','-','-an','-codec:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(out/'Passive Crossbow.mp4')],stdin=subprocess.PIPE)
 frames=[];marks=[];start=np.array([21.,0.])
 for j,(header,narr,end,n) in enumerate(stages):
  marks.append(len(frames))
  for k,t in enumerate(np.linspace(0,1,n)):
   x,y=start+(np.array(end)-start)*t*t*(3-2*t)
   im=frame(j,x,y)
   data=im.tobytes()
   for m in range([14,18,10,23,13,13][j] if k==n-1 else 1):pipe.stdin.write(data)
   if k==n-1:
    im.save(here/('phase'+str(j)+'.png'))
    if j==3:im.save(out/'At the cut.png')
   buf=io.BytesIO();im.save(buf,'WEBP',quality=89,method=2);frames.append(base64.b64encode(buf.getvalue()).decode())
  start=np.array(end);print(j,flush=True)
 pipe.stdin.close()
 assert not pipe.wait()
 (here/'frames.json').write_text(json.dumps([marks,frames]))
if __name__=='__main__':build(False)
