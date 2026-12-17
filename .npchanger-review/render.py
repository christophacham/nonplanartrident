from geom import *
from PIL import Image,ImageDraw,ImageFont
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
import meshoptimizer as mo
src=(root/'.working-dd15/hw/graphics3.py').read_text()
exec(src[src.index('def mesh(m,num):'):src.index('def export(name')])
def group(g,reduce=0):
 d=defaultdict(list)
 for n,c,m in g:
  if reduce and len(m.faces)>reduce and n.startswith('Core'):m=mesh(m,reduce)
  d[c].append(m)
 return {k:normals(tm.util.concatenate(ms)) for k,ms in d.items()}
def render(gg,eye,pt,h,dim=(840,640),hi=1,ao=True):
 win=vtk.vtkEGLRenderWindow();win.SetOffScreenRendering(1);win.SetSize(dim[0]*hi,dim[1]*hi);win.SetMultiSamples(0)
 ren=vtk.vtkRenderer();win.AddRenderer(ren)
 ren.SetBackground(.856,.892,.914);ren.SetBackground2(.983,.986,.99);ren.GradientBackgroundOn()
 eye=np.array(eye,float);pt=np.array(pt,float)
 for key,g in gg.items():
  for c,m in g.items():
   pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices),deep=True))
   cc=vtk.vtkCellArray();cc.SetData(3,numpy_to_vtkIdTypeArray(m.faces.ravel(),deep=True))
   b=vtk.vtkPolyData();b.SetPoints(pts);b.SetPolys(cc)
   b.GetPointData().SetNormals(numpy_to_vtk(np.ascontiguousarray(m.vertex_normals),deep=True))
   mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(b);a=vtk.vtkActor();a.SetMapper(mapper)
   metal=c in (steel,silver,gold,copper)
   p=a.GetProperty();p.SetColor(*[j/255 for j in bytes.fromhex(c)]);p.SetSpecular(.32 if metal else .11);p.SetSpecularPower(29 if metal else 42)
   p.SetInterpolationToPhong();p.SetAmbient(.32);p.SetDiffuse(.81)
   ren.AddActor(a)
 light=vtk.vtkLightKit();light.SetKeyLightIntensity(1.02);light.SetKeyLightAzimuth(-33);light.SetKeyLightElevation(44);light.SetKeyToFillRatio(2.1);light.SetKeyToHeadRatio(4.5);light.SetKeyToBackRatio(1.85);light.AddLightsToRenderer(ren)
 ren.SetUseSSAO(ao);ren.SetSSAOKernelSize(60);ren.SetSSAORadius(h*.032);ren.SetSSAOBias(h*.0005);ren.SetSSAOBlur(True);ren.UseFXAAOn()
 cam=ren.GetActiveCamera();cam.ParallelProjectionOn();cam.SetPosition(*(eye*950+pt));cam.SetFocalPoint(*pt);cam.SetViewUp(0,0,1);cam.SetParallelScale(h*.5);ren.ResetCameraClippingRange()
 win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.ReadFrontBufferOff();f.Update();a=f.GetOutput();v=vtk_to_numpy(a.GetPointData().GetScalars()).reshape(dim[1]*hi,dim[0]*hi,3)
 im=Image.fromarray(v[::-1]).resize(dim,Image.Resampling.LANCZOS)
 win.Finalize();return im
@lru_cache(None)
def part(k):return group(get(k),4500 if k in 'BZHMPXG' else 0)
def shift(g,p):return {c:m.copy().apply_translation(p) for c,m in g.items()}
def glb(gg,p):
 sc=tm.Scene()
 for k,g in gg.items():
  sc.graph.update(frame_to=k,frame_from=sc.graph.base_frame,matrix=np.eye(4))
  for c,m in g.items():
   o=m.copy().apply_transform(tm.transformations.rotation_matrix(-pi/2,[1,0,0])@np.diag([.001,.001,.001,1]))
   o.visual=tm.visual.TextureVisuals(material=tm.visual.material.PBRMaterial(name=c,baseColorFactor=list(bytes.fromhex(c))+[255],metallicFactor=.42 if c in [steel,silver,gold] else .07,roughnessFactor=.49,doubleSided=True))
   sc.add_geometry(o,node_name=k+' '+c,geom_name=k+' '+c,parent_node_name=k)
 sc.export(str(p))
 chk=tm.load_scene(p);print(p,len(chk.geometry),chk.bounds,flush=True)
def feed(pos,variant,active=False,end=False):
 x,y,z=pos
 a=Group()
 if end:arr=[[x,y,107],[x,y,123],[x+3,y+4,146],[x+15,y+11,169]]
 elif active:arr=[[x,y,107],[x,y,132],[x,y+7,154],[x,y+42,179],[x,y+77,222],[x,y+65,282],[x,160,346]]
 elif variant=='Tray' and y<0:arr=[[x,y,107],[x,y+6,130],[x,3,153],[x,31,190],[x,60,233]]
 else:arr=[[x,y,107+z],[x,y,126+z],[x+.5,y+3,143+z],[x+3,y+12,167+z],[x+5,y+39,187+z]]
 arr=np.array(arr,float);a.wire('PTFE',teal,arr,2.05)
 a.wire('Tool loom',wire,arr+np.array([9,1,0]),2.45)
 return group(a)
def air(x,y,end=False):
 a=Group()
 p=[[x,y+51,121],[x,y+71,121],[x+9,y+102,124],[x+37,y+134,139],[x+96,y+151,153],[125,342,180]]
 if end:p=p[:4]
 a.wire('CPAP 15',silver,p,8.55,460 if end else 860,.72)
 return group(a)
@lru_cache(None)
def old():
 d=pickle.load(open(root/'.working-dock/scene.pkl','rb'))
 base={k:defaultdict(list) for k in ['Printer','Beam','Slide']}
 for (n,c),m in d.items():
  key={'Frame':'Printer','Post':'Printer','Idler':'Printer','Slide':'Slide','Gantry':'Beam'}.get(n)
  if key is None:continue
  base[key][c].append(m.copy().apply_translation([195,0,-Z]))
 for k in base:base[k]={c:tm.util.concatenate(v) for c,v in base[k].items()}
 return base
@lru_cache(None)
def bed():
 v=cq.importers.importStep(str(out.parent/'T-frame/T frame - level.step')).val().Solids()
 a=Group()
 for i,g in enumerate(v):
  b=g.BoundingBox()
  if max(b.xlen,b.ylen,b.zlen)<18:continue
  if b.zmax<-425 or (b.ymax>327 and max(b.xlen,b.ylen)<190):continue
  a.put('T frame', ('798997' if b.zmax<-278.7 else '505F6A') if b.xlen>200 and b.ylen>180 else gray,g.translate((195,0,-Z)))
 return group(a)
def setup(var='Lift',r=0,t=2,dy=76,withframe=False,active=True):
 gg={}
 if var=='Lift':ry,rz=Y,198*r
 else:ry,rz=32-64*r,0
 yy=Y+dy if var=='Lift' else 32+dy
 xx=tips[t] if dy<85 else 0
 origin=(xx,yy,0)
 gg['Shared carriage']=shift(part('head'),origin)
 gg['CPAP']=air(xx,yy,not withframe)
 gg['Support']=group(frame(var))
 gg['Bar']=shift(part(var.lower()),[0,ry,rz])
 for i,(k,x) in enumerate(zip(codes,tips)):
  p=origin if t==i and active else (x,ry,rz)
  gg['Tool '+str(i+1)+' '+k]=shift(part(k),p)
  gg['Feed '+str(i+1)]=feed(p,var,t==i and active)
 if withframe:
  gg['R2 frame']=old()['Printer']
  gg['X beam']=shift(old()['Beam'],[0,yy-153.251,0])
  gg['Block']=shift(old()['Slide'],[xx,yy-153.251,0])
  gg['Bed']=bed()
 return gg
def single(ex=0,k='B'):
 return {'Head':part('head'),'Cartridge':shift(part(k),[0,-ex,0]),'Tube':feed([0,-ex,0],'Lift',end=True),'Hose':air(0,0,True)}
def pic(n,g,eye,pt,h,w=870,v=640,scale=1):
 im=render(g,eye,pt,h,(w,v),scale);im.save(n+'.png')
 im.thumbnail((700,470));im.save(n+'s.png')
 print('ok',n,flush=True)
if __name__=='__main__':
 pic('joined',single(),[.49,-1,.33],[0,9,74],165,680,720)
 pic('split',single(71),[1,-.78,.38],[0,-22,74],174,900,690)
 pic('lift',setup('Lift',0,2,63,False),[.55,-1,.49],[0,68,130],319,1090,704)
 pic('in',setup('Lift',1,2,105,True),[.55,-1,.42],[0,115,121],531,1090,735)
 pic('tray',setup('Tray',1,2,100,True),[.55,-1,.42],[0,55,95],425,1090,735)
