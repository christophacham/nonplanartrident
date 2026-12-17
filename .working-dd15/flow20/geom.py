import numpy as np,trimesh as tm,vtk
import glob,sys
from pathlib import Path
from vtk.util import numpy_support as ns
def get(i):
 if i==34:return tm.load("ref/cover.stl")
 if i in [36,37,34]:
  file,order,sign,shift={34:('front',(1,2,0),(1,1,1),(-.029583931,-29.4058313,47.4835777)),36:('left',(2,1,0),(1,1,-1),(-30.52898598,-6.90180683,43.48625755)),37:('right',(2,1,0),(-1,1,1),(30.46931076,-6.90279675,43.48611832))}[i]
  m=tm.load(glob.glob('../../nonplanar*/Individual*/4010 '+file+'*stl')[0])
  m.vertices=m.vertices[:,order]*sign+shift
  return m
 if i in [134,136,137]:
  return tm.load(glob.glob('../../trident r2 chris/_source*/parts/%d.stl'%(i-100))[0])
 return tm.load('ref/%s.stl'%i)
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
if __name__=='__main__':
 import cadquery as cq
 for j in [34,40,56,39,41,37,32]:
  g=cq.Shape.importBrep('ref/%d.brep'%j)
  g.exportStl(f'ref/g{j}.stl',tolerance=.025,relative=False)
