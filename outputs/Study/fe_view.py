import numpy as np, vtk
from vtk.util import numpy_support as ns
from PIL import Image
import matplotlib as mpl
from matplotlib import colormaps
g=np.load('FE2_2.0.npz')
p=g['p'].T.copy();f=g['f'].T.copy();disp=g['disp'].T
m=vtk.vtkPolyData();pts=vtk.vtkPoints();pts.SetData(ns.numpy_to_vtk(p,deep=True));m.SetPoints(pts)
fac=vtk.vtkCellArray();fac.SetData(3,ns.numpy_to_vtkIdTypeArray(f.astype('int64').flatten(),deep=True));m.SetPolys(fac)
col=(colormaps['viridis'](np.linalg.norm(disp,axis=1)/3.75)[:,:3]*255).astype('uint8')
m.GetPointData().SetScalars(ns.numpy_to_vtk(col,deep=True,array_type=vtk.VTK_UNSIGNED_CHAR))
n=vtk.vtkPolyDataNormals();n.SetInputData(m);n.ConsistencyOn();n.AutoOrientNormalsOn();n.SetFeatureAngle(55);n.Update()
mp=vtk.vtkPolyDataMapper();mp.SetInputData(n.GetOutput());mp.SetColorModeToDirectScalars()
actor=vtk.vtkActor();actor.SetMapper(mp);actor.GetProperty().SetAmbient(.47);actor.GetProperty().SetDiffuse(.6)
w=vtk.vtkEGLRenderWindow();w.SetOffScreenRendering(1);w.SetSize(1660,760);w.SetMultiSamples(4);r=vtk.vtkRenderer();w.AddRenderer(r);r.SetBackground(1,1,1);r.AddActor(actor);cam=r.GetActiveCamera()
cam.SetPosition(-95,-360,218);cam.SetViewUp(0,0,1);cam.SetFocalPoint(-16,0,11);cam.ParallelProjectionOn();cam.SetParallelScale(55);r.ResetCameraClippingRange()
w.Render();snap=vtk.vtkWindowToImageFilter();snap.SetInput(w);snap.ReadFrontBufferOff();snap.Update()
dat=ns.vtk_to_numpy(snap.GetOutput().GetPointData().GetScalars()).reshape(760,1660,3)[::-1]
im=Image.fromarray(dat);im.save('fe.png');im.resize((664,304)).save('fe_check.png')
w.Finalize()
