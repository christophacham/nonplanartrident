import os
from scenes import *
from PIL import Image
gr=pickle.load(open('scenes.pkl','rb'))
def view(file,cam,center,height,dim,tags,scale=1):
 w=vtk.vtkRenderWindow()
 w.SetOffScreenRendering(True)
 w.SetSize(dim[0]*scale,dim[1]*scale)
 w.SetMultiSamples(0)
 ren=vtk.vtkRenderer();w.AddRenderer(ren);ren.SetBackground(.88,.90,.93);ren.SetBackground2(.979,.983,.99);ren.GradientBackgroundOn()
 for (tag,c),m in gr.items():
  if tag not in tags:continue
  if file=='Rear' and tag=='Loom':continue
  pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices),deep=True))
  cc=vtk.vtkCellArray();cc.SetData(3,numpy_to_vtkIdTypeArray(m.faces.ravel(),deep=True))
  g=vtk.vtkPolyData();g.SetPoints(pts);g.SetPolys(cc)
  g.GetPointData().SetNormals(numpy_to_vtk(np.ascontiguousarray(m.vertex_normals),deep=True))
  mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(g);a=vtk.vtkActor();a.SetMapper(mapper)
  p=a.GetProperty();p.SetColor(*[j/255 for j in bytes.fromhex(c)]);p.SetSpecular(.19 if tag!='Frame' else .09);p.SetSpecularPower(33)
  p.SetInterpolationToPhong();p.SetAmbient(.32);p.SetDiffuse(.84)
  ren.AddActor(a)
 light=vtk.vtkLightKit();light.SetKeyLightIntensity(.98);light.SetKeyLightAzimuth(-35);light.SetKeyLightElevation(49);light.SetKeyToFillRatio(2.1);light.SetKeyToHeadRatio(6);light.SetKeyToBackRatio(2.1);light.AddLightsToRenderer(ren)
 ren.SetUseSSAO(False);ren.SetSSAOKernelSize(64);ren.SetSSAORadius(height*.027);ren.SetSSAOBias(height*.0004);ren.SetSSAOBlur(True);ren.UseFXAAOn()
 camx=ren.GetActiveCamera();camx.ParallelProjectionOn();camx.SetPosition(*(np.array(cam)*700+center));camx.SetFocalPoint(*center);camx.SetViewUp(0,0,1);camx.SetParallelScale(height*.5);ren.ResetCameraClippingRange()
 w.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(w);f.ReadFrontBufferOff();f.Update();a=f.GetOutput();v=vtk_to_numpy(a.GetPointData().GetScalars()).reshape(dim[1]*scale,dim[0]*scale,3)
 im=Image.fromarray(v[::-1]).resize(dim,Image.Resampling.LANCZOS)
 im.save(out/(file+'.png'));im.thumbnail((620,480));im.save(file+'.png')
 w.Finalize()
head=['Toolhead','Intakes','Splitter','Loom','SHT36','DD13']
view('Front',(.72,-1.65,.47),origin+[-10,8,94],222,(1400,1450),head,2)
view('Rear',(-1,1.5,.65),origin+[-3,19,89],214,(1400,1450),head,2)
view('Route',(.58,-1.1,.79),[-212,262,-247],558,(1800,1540),head+['Eco'],2)
view('Installed',(.56,-1.1,1.15),[-189,208,-120],530,(1900,1540),head+['Eco','Frame'],2)
