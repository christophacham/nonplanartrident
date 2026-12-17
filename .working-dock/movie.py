from render import *
import time
def gen():
 g=call(0,focus=True)
 u=Path(work/'frames');u.mkdir(exist_ok=True)
 # Orthographic camera stays fixed relative to the printer.
 per=48
 dims=(1280,864)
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
 cam=r.GetActiveCamera();cam.ParallelProjectionOn();pt=np.array([-353.0,25.4,-119.959])
 cam.SetPosition(*(pt+np.array([.23,-.91,2.78])*380));cam.SetFocalPoint(*pt);cam.SetViewUp(0,0,1);cam.SetParallelScale(36.5);r.ResetCameraClippingRange()
 capture=vtk.vtkWindowToImageFilter();capture.SetInput(w);capture.ReadFrontBufferOff()
 for f in range(per+1):
  if 'preview' in sys.argv and f not in [0,22,48]:continue
  progress=f/48
  if f<=14:q=pos(0,xb+16*(1-f/14),-6);ang=0
  elif f<=22:q=pos(0,xb,-6*(22-f)/8);ang=0
  else:ang=(f-22)*19/26;q=pos(ang)
  for tag,actor in actors:
   if tag in ['Shoe','Shoe screws','Lever']:
    tr=T(q)@rot(ang)@T(-pos())
   elif tag=='Head':tr=T(q-pos())
   elif tag=='Caddy':tr=T(q-pos()+[0,10*sin(radians(ang))+1.744*(1-cos(radians(ang))),0])
   else:continue
   mat=vtk.vtkMatrix4x4();mat.DeepCopy(tr.ravel());actor.SetUserMatrix(mat)
  w.Render();capture.Modified();capture.Update();buf=capture.GetOutput();v=vtk_to_numpy(buf.GetPointData().GetScalars()).reshape(dims[1]*2,dims[0]*2,3)
  image=Image.fromarray(v[::-1]).resize(dims,Image.Resampling.LANCZOS)
  image.save(u/f'{f:02}.png')
  image.thumbnail((740,500));image.save(u/f'{f:02}.webp',quality=83,method=5)
  if f in [0,22,48]:
   image.thumbnail((500,350));image.save(work/f'c{f}.png')
  if not f%10:print(f,flush=True)
 w.Finalize()
if __name__=='__main__':gen()
