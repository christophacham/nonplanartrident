from export_y import *
import vtk
from vtk.util import numpy_support as vt
def col(x):return tuple(v/255 for v in bytes.fromhex(x))
def resample(group):
    data=[]
    for n,g,c,m,k in group:
        vtx,tri=g.tessellate(.024,.13)
        p=np.asarray([v.toTuple() for v in vtx],dtype='f')
        f=np.array(tri,dtype=np.int64)
        data.append([n,p,f,c,m,k])
    return data
def unit(x):return x/np.linalg.norm(x)
def picture(group,name,direction,up,width=1536,height=1060,base='f3f6f8',pad=1.115):
    scene=vtk.vtkRenderer();scene.SetBackground(*col(base))
    win=vtk.vtkEGLRenderWindow();win.SetOffScreenRendering(True);win.SetSize(width,height)
    win.SetMultiSamples(0);win.AddRenderer(scene)
    scene.SetUseFXAA(True)
    for n,p,f,c,m,k in group:
        pts=vtk.vtkPoints();pts.SetData(vt.numpy_to_vtk(np.ascontiguousarray(p),deep=True))
        idx=vtk.vtkCellArray();idx.SetData(3,vt.numpy_to_vtkIdTypeArray(np.ascontiguousarray(f.ravel()),deep=True))
        shape=vtk.vtkPolyData();shape.SetPoints(pts);shape.SetPolys(idx)
        clean=vtk.vtkCleanPolyData();clean.SetInputData(shape);clean.SetTolerance(.000001)
        normals=vtk.vtkPolyDataNormals();normals.SetInputConnection(clean.GetOutputPort());normals.SetFeatureAngle(46);normals.ConsistencyOn()
        map=vtk.vtkPolyDataMapper();map.SetInputConnection(normals.GetOutputPort());map.ScalarVisibilityOff()
        actor=vtk.vtkActor();actor.SetMapper(map)
        pr=actor.GetProperty();pr.SetColor(*col(c));pr.SetAmbient(.31);pr.SetDiffuse(.67);pr.SetSpecular(.18 if c in [anod,accents,fork,blue] else .4);pr.SetSpecularPower(32);pr.SetInterpolationToPhong()
        scene.AddActor(actor)
    cam=scene.GetActiveCamera();cam.ParallelProjectionOn()
    forward=unit(np.array(direction));right=unit(np.cross(up,forward));upr=unit(np.cross(forward,right))
    R=np.stack([right,upr,forward])
    coords=np.vstack([p for _,p,*_ in group])@R.T
    ext=coords.max(0)-coords.min(0)
    at=(coords.max(0)+coords.min(0))*.5@R
    cam.SetFocalPoint(*at);cam.SetPosition(*(at+forward*640));cam.SetViewUp(*upr);cam.SetParallelScale(max(ext[0]*height/width,ext[1])*.5*pad)
    scene.ResetCameraClippingRange()
    scene.AutomaticLightCreationOff()
    for direc,power in [((-.48,.7,1.1),.84),((.88,.1,.48),.49),((.32,-1,.1),.46),((-.5,.8,-.87),.94)]:
        light=vtk.vtkLight();light.SetPosition(*(at+np.array(direc)@R*450));light.SetFocalPoint(*at);light.SetIntensity(power);scene.AddLight(light)
    scene.SetUseSSAO(True);scene.SetSSAOKernelSize(88);scene.SetSSAORadius(7.);scene.SetSSAOBias(.035);scene.SetSSAOBlur(True)
    win.Render()
    capture=vtk.vtkWindowToImageFilter();capture.SetInput(win);capture.ReadFrontBufferOff();capture.SetInputBufferTypeToRGB();capture.Update()
    writer=vtk.vtkPNGWriter();writer.SetInputConnection(capture.GetOutputPort());writer.SetFileName(str(here/'Views'/(name+'.png')));writer.Write();win.Finalize()
    print(name,flush=True)
if __name__=='__main__':
    g=stage()
    d=resample(g)
    picture(d,'Y-frame',(.3,-1,.87),(0,0,1),1630,1120)
    picture(d,'View from above',(0,0,1),(0,1,0),1420,1250,'ffffff')
    picture(d,'View from below',(-.25,.65,-1),(0,1,0),1450,1190)
    picture(resample(exploded(g)),'Exploded',(.44,-1.,.61),(0,0,1),1580,1300,'ffffff')
    picture(resample(at(everything(),20,5,0)),'Tilted bed',(-.2,-1,-.70),(0,0,1),1480,938)
