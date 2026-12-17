s=open('movie.py').read().split('win=vtk')[0]
exec(s)
win=vtk.vtkEGLRenderWindow();win.SetOffScreenRendering(1);win.SetSize(1560,680);win.SetMultiSamples(8)
ren=vtk.vtkRenderer();win.AddRenderer(ren);ren.SetBackground(rgb('#f1f5f7'))
k=0
angle=28
r,o,z,sl=poses(angle,215)
items=[(n,unplace(g,k),c) for n,g,c in arm(k)]
for n,g,c in base()[10:12]:
 items.append((n,unplace(rotate3(g,r,o-[0,0,z[k]]),k),c))
for u,g,c in items:
 ren.AddActor(actor(asmesh(g),colors[c]))
cam=ren.GetActiveCamera();cam.SetPosition(204,-510,300);cam.SetViewUp(0,0,1);cam.SetFocalPoint(-5,0,-10);cam.ParallelProjectionOn();cam.SetParallelScale(48);ren.ResetCameraClippingRange()
snap=vtk.vtkWindowToImageFilter();snap.SetInput(win);snap.ReadFrontBufferOff();snap.ShouldRerenderOff()
win.Render();snap.Modified();snap.Update()
b=vn.vtk_to_numpy(snap.GetOutput().GetPointData().GetScalars()).reshape(680,1560,3)[::-1]
im=Image.new('RGB',(1560,920),'#ffffff');im.paste(Image.fromarray(b),(0,95))
draw=ImageDraw.Draw(im);navy='#163247';gray='#52677b';teal='#08746d'
def text(x,y,s,size=21,col=navy,bold=False,anc='lm'):draw.text((x,y),s,font=font(size,bold),fill=col,anchor=anc)
draw.rectangle((0,0,1560,94),fill=navy)
text(38,46,'TRIDENT 250    /    Front left slide',34,'white',True);text(1522,46,'28° tilt     •     Plate hidden',25,'#98e4d8',True,'rm')
for i,(title,a) in enumerate([('Z carriage','One printed body, 36 mm deep'),('Ball and rods','Ø12 mm ball on two Ø3 mm rods'),('End cap','Two screws retain the rods and magnet')]):
 text(38+500*i,822,title,25,teal,True);text(38+500*i,866,a,22,gray)
im.save('Front slide.png');win.Finalize()
