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
        normals=vtk.vtkPolyDataNormals();normals.SetInputConnection(clean.GetOutputPort());normals.SetFeatureAngle(28);normals.ConsistencyOn()
        map=vtk.vtkPolyDataMapper();map.SetInputConnection(normals.GetOutputPort());map.ScalarVisibilityOff()
        actor=vtk.vtkActor();actor.SetMapper(map)
        pr=actor.GetProperty();pr.SetColor(*col(c));pr.SetAmbient(.24);pr.SetDiffuse(.74);pr.SetSpecular(.15 if c in [anod,accents,fork,blue] else .4);pr.SetSpecularPower(32);pr.SetInterpolationToPhong()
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
    scene.SetUseSSAO(False);scene.SetSSAOKernelSize(88);scene.SetSSAORadius(7.);scene.SetSSAOBias(.035);scene.SetSSAOBlur(True)
    win.Render()
    capture=vtk.vtkWindowToImageFilter();capture.SetInput(win);capture.ReadFrontBufferOff();capture.SetInputBufferTypeToRGB();capture.Update()
    writer=vtk.vtkPNGWriter();writer.SetInputConnection(capture.GetOutputPort());writer.SetFileName(str(here/'Views'/(name+'.png')));writer.Write();win.Finalize()
    print(name,flush=True)
from forks import *
def detail(k,old=False):
    body=previous.formed(k) if old else formed(k)
    a=[('Fork',body,'3a4d61', 'z',k)]
    items=[(n,g,c,m,k)for n,g,c,m in eyeGroup()]
    scene=a+items+[(n,replace_station((n,g,c,m),k)[1],c,m,k)for n,g,c,m in mech(k) if m=='block' and n.startswith(('Roll carrier','MGN12C','Carrier M3'))]
    for n,g,c,m,j in common():
        if j==k and ('T8 flange' in n or 'Z fitting' in n):
            l=moving(g.translate(tuple(-eyes[k])),basis(k).T,np.zeros(3))
            if 'T8 flange' in n or (bounds(l)[1][2]<-6 and abs(bounds(l)[0][1])<14 and bounds(l)[0][0]>(-116 if k==2 else -68)):
                scene.append((n,l,c,m,k))
    tag='Before' if old else 'Revised'
    # Look toward the flat nut side and pin so the complete fork is visible.
    picture(resample(scene),tag+' joint '+str(k),(.45,-.85,-1.35),(0,-1,0),1400,640,'f2f5f6',1.105)
    picture(resample(a),tag+' fork '+str(k),(.42,-1,.68),(0,0,1),1000,550,'f2f5f6',1.15)
if __name__=='__main__':
    if sys.argv[1]=='bed':picture(resample(at(revised(),20,5,0)),'Under the bed',(-.16,-1,-1.05),(0,0,1),1330,920)
    else:
        detail(int(sys.argv[1]));detail(int(sys.argv[1]),True)
