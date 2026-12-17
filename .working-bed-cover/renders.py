from channel import *
import finalviz as rt
from poses import getpose
from project import t as plate
from init import mat,mesh as vtkgeo,camera,lights,model,ren,window,save
import vtk
from pathlib import Path
import zipfile
colors=['272d34','383f48','4c5562','4c5562','343a44']
def show(m,c):
 g=vtkgeo(np.array(m.vertices),np.array(m.faces))
 return mat(g,c,True)
def render(i,opened,fn):
 a,h=getpose(i)
 ren.RemoveAllViewProps()
 ren.SetBackground(.925,.938,.953)
 model();items=ren.GetActors();items.InitTraversal()
 for j in range(items.GetNumberOfItems()):
  ob=items.GetNextActor()
  if ob.GetObjectName()=='plate':rt.setmat(ob,a)
  if ob.GetObjectName()=='rear':ob.SetPosition(0,0,h)
 rt.wall(False)
 parts=loadparts()
 for j,g in enumerate(parts):
  if j==0 and opened:continue
  act=show(mesh(g),colors[j])
  if j==4:act.SetPosition(0,0,h)
 front,mount,moving=hardware()
 for j,g in enumerate(front):
  if j<8 and opened:continue
  show(mesh(g),'a1acb4')
 for x,z in (lidholes+fixed)[4 if opened else 0:]:
  y=yf if (x,z) in lidholes else ys
  rt.tube([[x,y-1.61,z],[x,y-1.79,z]],1.44,'20272e',6)
 for g in mount:show(mesh(g),'a1acb4')
 for g in moving:show(mesh(g),'a1acb4').SetPosition(0,0,h)
 if opened:
  for x,z in lidholes:
   rt.tube([[x,yj,z],[x,yj-.2,z]],2.5,'c69348')
   rt.tube([[x,yj-.21,z],[x,yj-.3,z]],1.55,'191e21')
 rt.tube(path(h),4.25,'14c1b3' if opened else '31383e',36)
 rt.tube(tilt(a,h),4.25,'e9a442' if opened else '31383e',36)
 rt.setmat(rt.box([-261,269,-315],[-245,282,-303],rt.D,2.5),a)
 for x,z in [(-248,-332+h),(-248,-341+h),(-305,-396),(-305,-412)]:
  rt.tube([[x,364.15,z-1.2],[x,364.15,z+1.2]],5.1,'21272c',20)
 # machine focus, rear wall cutaway
 camera((-238.,359.,-337.),(-.48,-1,.034),360)
 window.SetSize(2100,2000)
 save(str(D/fn),2)
def plates():
 ren.RemoveAllViewProps();ren.SetBackground(.92,.932,.946)
 rt.box([0,0,-3],[340,320,-.14],'c4cbd1',1.1)
 for x in range(10,340,10):rt.tube([[x,0,-.12],[x,320,-.12]],.14,'a3afb8',6)
 for y in range(10,320,10):rt.tube([[0,y,-.12],[340,y,-.12]],.14,'a3afb8',6)
 for m,n,x,y in plate:
  a=show(m,'313942')
  a.SetPosition(x-m.bounds.mean(0)[0],y-m.bounds.mean(0)[1],-m.bounds[0,2])
 cam=ren.GetActiveCamera()
 cam.SetViewUp(0,0,1);cam.SetPosition(274,-386,930);cam.SetFocalPoint(170,160,4)
 cam.ParallelProjectionOn();cam.SetParallelScale(200)
 ren.ResetCameraClippingRange()
 for fn,res in [('thumb.png',512),('tiny.png',128),('H2S plate.png',1250)]:
  window.SetSize(res*2,res*2)
  save(str(D/fn) if res>600 else fn,2)
 with zipfile.ZipFile('plate/studio.3mf') as z,zipfile.ZipFile(D/'H2S - Inside cover - one plate.3mf','w',zipfile.ZIP_DEFLATED) as out:
  for f in z.namelist():
   if 'plate_1' not in f:out.writestr(f,z.read(f))
  out.write('thumb.png','Metadata/plate_1.png');out.write('tiny.png','Metadata/plate_1_small.png')
if __name__=='__main__':
 lights()
 if sys.argv[1]=='p':plates()
 else:
  render(2,False,'Installed cover.png')
  render(2,True,'Cover off.png')
