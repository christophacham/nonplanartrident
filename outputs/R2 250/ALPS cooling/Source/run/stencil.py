import numpy as np, trimesh as tm, vtk
from vtk.util import numpy_support as ns
def poly(m):
 p=vtk.vtkPoints();p.SetData(ns.numpy_to_vtk(m.vertices,deep=True))
 c=vtk.vtkCellArray();c.SetData(3,ns.numpy_to_vtkIdTypeArray(m.faces.ravel(),deep=True))
 g=vtk.vtkPolyData();g.SetPoints(p);g.SetPolys(c)
 return g
def vox(m,x,y,z):
 g=poly(m)
 st=vtk.vtkPolyDataToImageStencil();st.SetInputData(g);st.SetOutputOrigin(x[0],y[0],z[0]);st.SetOutputSpacing(x[1]-x[0],y[1]-y[0],z[1]-z[0]);st.SetOutputWholeExtent(0,len(x)-1,0,len(y)-1,0,len(z)-1)
 u=vtk.vtkImageStencilToImage();u.SetInputConnection(st.GetOutputPort());u.SetInsideValue(1);u.SetOutsideValue(0);u.SetOutputScalarTypeToUnsignedChar();u.Update()
 return ns.vtk_to_numpy(u.GetOutput().GetPointData().GetScalars()).reshape((len(z),len(y),len(x))).transpose(2,1,0).copy()
