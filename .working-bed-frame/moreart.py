from art import *
from project import t
import zipfile
for m,n,x,y in t:
 m.apply_translation([x,y,0]-m.bounds.mean(0)+np.array([0,0,m.extents[2]/2]))
 vs=vtk.vtkPoints();vs.SetData(ns.numpy_to_vtk(np.ascontiguousarray(m.vertices,dtype='f'),deep=True))
 cs=vtk.vtkCellArray();cs.SetData(3,ns.numpy_to_vtkIdTypeArray(np.ascontiguousarray(m.faces.reshape(-1),dtype=np.int64),deep=True))
 geo=vtk.vtkPolyData();geo.SetPoints(vs);geo.SetPolys(cs);ma=vtk.vtkPolyDataMapper();ma.SetInputData(geo)
 act=vtk.vtkActor();act.SetMapper(ma);act.GetProperty().SetColor(.23,.25,.29);ren.AddActor(act)
show(box((0,0,-3),(340,320,-.2),4),'ccd3db')
for n,sz in [('plate_1',512),('plate_1_small',128)]:pic(n,(170,160,1),(.12,-.50,1.5),380,sz,sz)
with zipfile.ZipFile('plate/studio.3mf') as old,zipfile.ZipFile(out/'H2S - T frame cable supports.3mf','w',zipfile.ZIP_DEFLATED) as new:
 for f in old.namelist():new.writestr(f,old.read(f))
 for n in ['plate_1','plate_1_small']:
  new.write(out/(n+'.png'),'Metadata/'+n+'.png'); (out/(n+'.png')).rename(n+'.png')
