from scene import *
def view(g,eye,pt,height,dim,hi=1):
 w=vtk.vtkRenderWindow();w.SetOffScreenRendering(True)
 w.SetSize(dim[0]*hi,dim[1]*hi)
 w.SetMultiSamples(0)
 ren=vtk.vtkRenderer();w.AddRenderer(ren);ren.SetBackground(.853,.89,.92);ren.SetBackground2(.967,.978,.989);ren.GradientBackgroundOn()
 for (tag,c),m in g.items():
  pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices),deep=True))
  cc=vtk.vtkCellArray();cc.SetData(3,numpy_to_vtkIdTypeArray(m.faces.ravel(),deep=True))
  b=vtk.vtkPolyData();b.SetPoints(pts);b.SetPolys(cc)
  b.GetPointData().SetNormals(numpy_to_vtk(np.ascontiguousarray(m.vertex_normals),deep=True))
  mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(b);a=vtk.vtkActor();a.SetMapper(mapper)
  p=a.GetProperty();p.SetColor(*[j/255 for j in bytes.fromhex(c)]);p.SetSpecular(.14 if tag!='Frame' else .09);p.SetSpecularPower(32)
  p.SetInterpolationToPhong();p.SetAmbient(.31);p.SetDiffuse(.83)
  ren.AddActor(a)
 light=vtk.vtkLightKit();light.SetKeyLightIntensity(1.03);light.SetKeyLightAzimuth(-29);light.SetKeyLightElevation(48);light.SetKeyToFillRatio(2.1);light.SetKeyToHeadRatio(5);light.SetKeyToBackRatio(2.1);light.AddLightsToRenderer(ren)
 ren.SetUseSSAO(height>350);ren.SetSSAOKernelSize(60);ren.SetSSAORadius(height*.023);ren.SetSSAOBias(height*.00085);ren.SetSSAOBlur(True);ren.UseFXAAOn()
 cam=ren.GetActiveCamera();cam.ParallelProjectionOn();cam.SetPosition(*(np.array(eye)*720+pt));cam.SetFocalPoint(*pt);cam.SetViewUp(0,0,1);cam.SetParallelScale(height*.5);ren.ResetCameraClippingRange()
 w.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(w);f.ReadFrontBufferOff();f.Update();a=f.GetOutput();v=vtk_to_numpy(a.GetPointData().GetScalars()).reshape(dim[1]*hi,dim[0]*hi,3)
 im=Image.fromarray(v[::-1]).resize(dim,Image.Resampling.LANCZOS)
 w.Finalize(); return im
def plate(k,G,eye,pt,h,dim,hi=1):
 im=view(G,eye,np.asarray(pt),h,dim,hi);im.save(work/(k+'.png'));im.thumbnail((520,450));im.save(work/(k+'_s.png'))
if __name__=='__main__':
 m=call()
 for name,eye in [('whole',[.49,-1,.51]),('left',[-.45,-1,.65])]:
  plate(name,m,eye,[-195,163,-304],808,(1040,1350))
 g=call(0,focus=True)
 for name,eye,center,h in [('first',[.57,-1,1.16],[-357,25,-119],95),('first2',[-.46,-1,1.28],[-357,25,-119],95),('front',[-.29,-1,.44],[-350,30,-125],145),('mount',[.56,-1,.48],[-376,17,-112],60)]:
  plate(name,g,eye,center,h,(980,708))
