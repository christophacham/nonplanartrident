from export_forks import *
import numpy as np
g=formed(2);g=g.translate(tuple(-bounds(g)[0]));ff=here/'Parts'/'Joint'/'Rear fork.step';q=cq.importers.importStep(str(ff)).val()
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
import vtk
from vtk.util import numpy_support as vt
for a in (g,q):
    print(len(a.Faces()),bounds(a),volume(a))
    v=GProp_GProps();print(BRepGProp.VolumePropertiesGK_s(a.wrapped,v,1e-8),v.Mass())
for f in g.Faces():
    v=f.Area();z=f.Center()
    t=min(q.Faces(),key=lambda v:(v.Center()-z).Length)
    if abs(t.Area()-v)>.01:print(f.geomType(),v,t.Area(),z.toTuple(),bounds(f).ravel().round(2))
for i,a in enumerate([g,q]):
    a.exportStl('comp%d.stl'%i,.004,.06,relative=False)
    m=trimesh.load('comp%d.stl'%i)
    print(m.volume, m.is_volume,m.euler_number,len(m.faces))
for i in [0,1]:
 f=vtk.vtkSTLReader();f.SetFileName('comp%d.stl'%i);f.Update();f2=vtk.vtkSTLReader();f2.SetFileName('comp%d.stl'%(1-i));f2.Update()
 diff=vtk.vtkDistancePolyDataFilter();diff.SetInputConnection(0,f.GetOutputPort());diff.SetInputConnection(1,f2.GetOutputPort());diff.SignedDistanceOff();diff.ComputeSecondDistanceOff();diff.Update()
 data=diff.GetOutput();d=vt.vtk_to_numpy(data.GetPointData().GetArray('Distance'));print(np.percentile(d,[50,99,100]),data.GetPoint(d.argmax()))
