import vtk,numpy as np
from vtk.util import numpy_support as ns
from matplotlib import colormaps
from PIL import Image,ImageDraw,ImageFont
win=vtk.vtkEGLRenderWindow();win.SetSize(1500,504); win.SetOffScreenRendering(1);win.SetMultiSamples(4)
color=colormaps['viridis']
for i,k in enumerate([0,2]):
 a=np.load('Parts/Arm%d_2.8.npz'%k)
 xyz=a['p'].T.copy();tel=a['t'].T;U=a['disp'].T
 ren=vtk.vtkRenderer();ren.SetBackground(1,1,1);ren.SetViewport(i*.5,0,i*.5+.5,1);win.AddRenderer(ren)
 if i:
  xyz=xyz[:,[1,0,2]]*np.array([-1,1,1])
 p=vtk.vtkPoints();p.SetData(ns.numpy_to_vtk(np.ascontiguousarray(xyz),deep=True))
 c=vtk.vtkCellArray();c.SetData(4,ns.numpy_to_vtkIdTypeArray(tel.astype('int64').ravel(),deep=True))
 g=vtk.vtkUnstructuredGrid();g.SetPoints(p);g.SetCells(vtk.VTK_TETRA,c)
 col=np.round(color(np.minimum(1.,np.linalg.norm(U,axis=1)/.55))[:,:3]*255).astype('uint8')
 g.GetPointData().SetScalars(ns.numpy_to_vtk(col,deep=True))
 mp=vtk.vtkDataSetMapper();mp.SetInputData(g);mp.SetColorModeToDirectScalars()
 act=vtk.vtkActor();act.SetMapper(mp);act.GetProperty().SetAmbient(.50);act.GetProperty().SetDiffuse(.54);ren.AddActor(act)
 cam=ren.GetActiveCamera()
 ctr=(xyz.min(0)+xyz.max(0))/2
 cam.SetPosition(*(ctr+np.array([120,-480,270])));cam.SetViewUp(0,0,1);cam.SetFocalPoint(*ctr);cam.ParallelProjectionOn();cam.SetParallelScale(66)
 ren.ResetCameraClippingRange()
win.Render()
snap=vtk.vtkWindowToImageFilter();snap.SetInput(win);snap.ReadFrontBufferOff();snap.Update()
img=Image.new('RGB',(1500,895),'white');img.paste(Image.fromarray(ns.vtk_to_numpy(snap.GetOutput().GetPointData().GetScalars()).reshape(504,1500,3)[::-1]),(0,181));d=ImageDraw.Draw(img)
navy='#163247';muted='#4b6577'
def txt(x,y,t,size=23,b=False,c=navy,anc='lm'):
 f=ImageFont.truetype('/usr/share/fonts/noto/NotoSans-'+('Bold' if b else 'Regular')+'.ttf',size)
 d.text((x,y),t,font=f,fill=c,anchor=anc)
d.rectangle((0,0,1500,83),fill=navy)
txt(37,39,'V27    /    Printed arm displacement',32,True,'white');txt(1464,40,'36 kg payload  +  2.8 kg moving platform',23,True,'#98e4d8','rm')
for i,(name,head) in enumerate([('Front left','0.52 mm at the socket   •   30° tilt, heading 298°'),('Rear','0.41 mm at the socket   •   30° tilt, heading 140°')]):
 txt(38+750*i,126,name,29,True); txt(38+750*i,167,head,22,False,muted)
d.line((750,110,750,680),fill='#dae2e7',width=2)
txt(37,738,'Displacement (mm)',22,True)
for j in range(700):d.line((300+j,716,300+j,737),fill=tuple(int(255*l) for l in color(j/699)[:3]))
for z in range(6):txt(300+140*z,759,f'{z*.11:.2f}',18,False,muted,'mm')
txt(1460,736,'Undeformed geometry',21,False,muted,'rm')
d.line((35,793,1466,793),fill='#dae2e7',width=2)
txt(37,826,'The two views show separate peak cases. Colour indicates local motion. The hottest colour need not be a crack location.',21,False,navy)
txt(37,861,'Ideal solid ASA with fixed nut and rail seats. The study excludes layer separation, fastener slip, creep and heat.',21,False,muted)
img.save('Arm deflection.png');win.Finalize()
