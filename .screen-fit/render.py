from fit import *
import os
from pathlib import Path
os.environ['F']='../.working-fascia/build'
exec(Path('../.working-rear-edge/view.py').read_text().split('ren.RemoveAllLights()')[0])
ren.RemoveAllLights()
for vec,clr,amp in [((-.64,-.84,.94),(1,.99,.98),.88),((.8,-.65,-.1),(.91,.93,1),.55),((.12,-.2,-.95),(.87,.94,1),.49),((-.4,.7,.7),(1,.97,.91),.6)]:
 l=vtk.vtkLight();l.SetPosition(*(np.array([0,-35,-552])+np.array(vec)*1500));l.SetFocalPoint(0,-35,-552);l.SetColor(*clr);l.SetIntensity(amp);ren.AddLight(l)
ren.SetBackground(.941,.952,.963)
def group(rev):
 ren.RemoveAllViewProps()
 show(tm.load('black.stl' if rev else '../.front-mesh/black.stl'),'42484e')
 show(tm.load('fineaccent.stl'),'ec1b1b')
 for n in ['leftshell','rightshell','leftpad','rightpad']:
  show(tm.load(F/(n+'.stl')),'353a3f' if 'pad' not in n else 'e92024')
 show(M['2727 Pi and display'],'121a22').GetProperty().SetSpecular(.115)
 for key in ['0031 Pi and display','0034 Pi and display']:show(M[key],'1d2227')
for i in [1,0]:
 group(i)
 a=np.deg2rad(35)
 def pt(x,t):return (x,-4.441-t*np.cos(a),-521-t*np.sin(a))
 normal=(0,-np.sin(a),np.cos(a))
 if i:
  pic('kit/Installed',(0,-30,-553),(-.24,-1,.55),146,1680,600)
  pic('kit/Display',pt(0,45.73),normal,118,1480,764)
 pic('corner'+str(i),pt(-67,6),normal,22,800,570)
 pic('bottom'+str(i),pt(-67,84.8),normal,22,800,570)
