import os,numpy as np,vtk
from vtk.util import numpy_support as vt
from pathlib import Path
import matplotlib as mpl
from matplotlib import pyplot as plt
base=Path(__file__).resolve().parent.parent
dest=base/'Views'
def render(key):
    A=np.load(key+'.npz')
    p,b,u=A['p'],A['b'],A['u']
    pts=vtk.vtkPoints();pts.SetData(vt.numpy_to_vtk(np.ascontiguousarray(p),deep=True))
    cells=vtk.vtkCellArray();cells.SetData(3,vt.numpy_to_vtkIdTypeArray(np.ascontiguousarray(b.astype('int64').ravel()),deep=True))
    model=vtk.vtkPolyData();model.SetPoints(pts);model.SetPolys(cells)
    rgb=mpl.colormaps['viridis'](np.linalg.norm(u,axis=1)/1.2)[:,:3]
    model.GetPointData().SetScalars(vt.numpy_to_vtk(np.ascontiguousarray(255*rgb,dtype='uint8'),deep=True))
    mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(model)
    actor=vtk.vtkActor();actor.SetMapper(mapper)
    actor.GetProperty().LightingOff()
    edge=vtk.vtkFeatureEdges();edge.SetInputData(model);edge.SetFeatureAngle(39);edge.ManifoldEdgesOff();edge.ColoringOff()
    M=vtk.vtkPolyDataMapper();M.SetInputConnection(edge.GetOutputPort());M.ScalarVisibilityOff()
    outline=vtk.vtkActor();outline.SetMapper(M);outline.GetProperty().SetColor(.05,.11,.17);outline.GetProperty().SetLineWidth(1.75)
    scene=vtk.vtkRenderer();scene.AddActor(actor);scene.AddActor(outline);scene.SetBackground(1,1,1)
    win=vtk.vtkEGLRenderWindow();win.SetOffScreenRendering(True);win.SetSize(1270,772);win.AddRenderer(scene)
    cam=scene.GetActiveCamera();cam.ParallelProjectionOn();cam.SetPosition(60,-331,250);cam.SetViewUp(0,0,1);cam.SetFocalPoint(-65,-6,9);cam.SetParallelScale(54);scene.ResetCameraClippingRange();win.Render()
    cap=vtk.vtkWindowToImageFilter();cap.SetInput(win);cap.ReadFrontBufferOff();cap.SetInputBufferTypeToRGB();cap.Update();rgb=vt.vtk_to_numpy(cap.GetOutput().GetPointData().GetScalars()).reshape(772,1270,3)[::-1].copy();win.Finalize();return rgb
fig=plt.figure(figsize=(11,4.8))
for i,(n,k,d) in enumerate([('Original rear fork','back','1.167 mm'),('Reinforced rear fork','rearFinal','0.742 mm')]):
    ax=fig.add_axes([.5*i,.20,.5,.70]);ax.imshow(render(k+'-base-1.55'));ax.set_axis_off()
    fig.text(.25+.5*i,.93,n+'    /    '+d,ha='center',va='center',size=13,color='#133746',weight='bold')
cax=fig.add_axes([.22,.166,.56,.035])
cb=fig.colorbar(mpl.cm.ScalarMappable(norm=mpl.colors.Normalize(0,1.2),cmap='viridis'),cax=cax,orientation='horizontal');cb.set_label('Displacement magnitude (mm)   /   100 N at the pin   /   undeformed geometry',size=10,labelpad=6)
fig.savefig(dest/'Fork displacement.png',dpi=178)
