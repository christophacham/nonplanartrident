"""Two views of each joint, rendered directly from the exported CAD meshes."""
from library import *
from vtk.util import numpy_support as ns
import vtk,base64,json,gzip
meshes=json.loads(gzip.decompress(base64.b64decode((cache/'parts.txt').read_bytes())))
W,H=1680,1030
win=vtk.vtkEGLRenderWindow()
win.SetOffScreenRendering(1);win.SetMultiSamples(4);win.SetSize(W,H)
def rgb(t):return tuple(a/255 for a in bytes.fromhex(t))
def viewport(x0,y0,x1,y1,color):
    r=vtk.vtkRenderer();win.AddRenderer(r)
    r.SetViewport(x0/W,1.-y1/H,x1/W,1.-y0/H); r.SetBackground(*rgb(color));return r
def lettering(r,x,y,text,size,col,bold=False):
    actor=vtk.vtkTextActor(); actor.SetInput(text)
    style=actor.GetTextProperty();style.SetColor(*rgb(col));style.SetFontSize(size)
    style.SetFontFamily(vtk.VTK_FONT_FILE);style.SetFontFile('/usr/share/fonts/noto/NotoSans-'+('Bold' if bold else 'Regular')+'.ttf')
    actor.SetPosition(x,y);r.AddViewProp(actor)
def solid(ren,p,tri,col,gloss):
    pts=vtk.vtkPoints();pts.SetData(ns.numpy_to_vtk(np.ascontiguousarray(p,dtype='f'),deep=True))
    cells=vtk.vtkCellArray();cells.SetData(3,ns.numpy_to_vtkIdTypeArray(np.asarray(tri,dtype=np.int64).ravel(),deep=True))
    data=vtk.vtkPolyData();data.SetPoints(pts);data.SetPolys(cells)
    norm=vtk.vtkPolyDataNormals();norm.SetInputData(data);norm.SetFeatureAngle(48);norm.ConsistencyOn();norm.Update()
    ma=vtk.vtkPolyDataMapper();ma.SetInputData(norm.GetOutput());ma.ScalarVisibilityOff()
    act=vtk.vtkActor();act.SetMapper(ma)
    prop=act.GetProperty();prop.SetColor(*rgb(col));prop.SetInterpolationToPhong();prop.SetAmbient(.33);prop.SetDiffuse(.63);prop.SetSpecular(.52 if gloss else .12);prop.SetSpecularPower(38)
    ren.AddActor(act)
a=angles[0]*math.pi/180
basis=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
rot,offset,z,travel=radial(15,330)
def panel(n,cut):
    x0=12+840*n
    top,bottom=(603,953) if cut else (109,593)
    r=viewport(x0,top,x0+816,bottom,'eaf0f3' if cut else 'f3f6f7')
    for kind,name,col,grp,k,m,sec,vertices,faces in meshes:
        if kind not in (0,n+1) or k!=0 or sec not in (0,2 if cut else 1):continue
        p=np.frombuffer(base64.b64decode(vertices),'<i2').reshape(-1,3)/50.
        f=np.frombuffer(base64.b64decode(faces),'<u4').reshape(-1,3)
        if m=='stud':p=p@rot.T+offset-[0,0,z[0]]
        if m=='slide':p+=np.r_[dirs[0],0]*travel[0]
        p=(p-points[0])@basis
        if name=='Bar magnet':col='995f56'
        if m=='stud':col='c98636' if n==0 or 'ball' in name else '849bad'
        if name.startswith('HIWIN MGN12C'):col='485a68'
        if grp=='arm':col='384857'
        solid(r,p,f,col,m=='stud' or name.startswith(('Guide','Shaft')))
    for pos,amp in [((-.65,-.7,1),.9),((.6,-.4,.4),.47),((.12,.7,.9),.93),((-.6,-.4,-.55),.35)]:
        l=vtk.vtkLight();l.SetPosition(*pos);l.SetFocalPoint(0,0,0);l.SetColor(1.,1.,1.);l.SetIntensity(amp);r.AddLight(l)
    cam=r.GetActiveCamera();cam.ParallelProjectionOn()
    look=np.array([1,0,-1] if cut else [-18,0,-8])
    cam.SetFocalPoint(*look);cam.SetPosition(*(look+np.array([.065,-1,.135] if cut else [.43,-1,.62])*565));cam.SetViewUp(0,0,1)
    cam.SetParallelScale(26 if cut else 55);r.ResetCameraClippingRange()
viewport(0,0,W,H,'d5dfe2')
for i in range(2):
    left=840*i
    bar=viewport(left+12,9,left+828,108,'ffffff')
    lettering(bar,26,46,'V2    One-piece arm' if i else 'V1    Twin shafts',32,'006d6c' if i else '243442',True)
    lettering(bar,27,12,'One 100 mm rail   /   Four top screws' if i else 'Two 80 mm shafts   /   Removable end bridge',21,'526675')
    foot=viewport(left+12,953,left+828,1020,'ffffff')
    lettering(foot,25,21,'The socket clamps directly to the short carriage.' if i else 'Two bushes guide the socket along the shafts.',23,'263d48')
    panel(i,False);panel(i,True)
win.Render()
bf=vtk.vtkWindowToImageFilter();bf.SetInput(win);bf.SetInputBufferTypeToRGB();bf.ReadFrontBufferOff();bf.Update()
out=vtk.vtkPNGWriter();out.SetInputConnection(bf.GetOutputPort());out.SetFileName(str(dest/'V1 and V2.png'));out.Write()
