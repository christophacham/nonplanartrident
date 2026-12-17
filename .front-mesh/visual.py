import os
from pathlib import Path
os.environ['F']='../.working-fascia/build'
exec(Path('../.working-rear-edge/view.py').read_text().split('ren.RemoveAllLights()')[0])
ren.RemoveAllLights()
for vec,clr,amp in [((-.64,-.84,.94),(1,.99,.98),.88),((.8,-.65,-.1),(.91,.93,1),.55),((.12,-.2,-.95),(.87,.94,1),.49),((-.4,.7,.7),(1,.97,.91),.6)]:
 l=vtk.vtkLight();l.SetPosition(*(np.array([0,-35,-552])+np.array(vec)*1500));l.SetFocalPoint(0,-35,-552);l.SetColor(*clr);l.SetIntensity(amp);ren.AddLight(l)
ren.SetBackground(.941,.952,.963)
def demo(variant):
 ren.RemoveAllViewProps()
 show(tm.load('black.stl' if variant else '../.working-pi-ties/black.stl'),'434950')
 show(tm.load('fineaccent.stl'),'ed171b')
 for n in ['leftshell','rightshell','leftpad','rightpad']:
  show(tm.load(F/(n+'.stl')),'343a41' if 'pad' not in n else 'e92024')
 show(tm.load(F/'52.stl'),'24292f')
for i in [1,0]:
 demo(i)
 pic('kit/Front mesh' if i else 'kit/Original', (0,-24,-555),(0,-1,0),92,1638,360)
 if i:
  pic('kit/Detail',(-121,-22,-554),(-.46,-1,.22),95,1235,735)
  pic('kit/Perspective',(0,-32,-551),(-.38,-1,.31),145,1620,580)
