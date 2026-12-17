from mockcam import *
from d17 import out
import inspect
from mockcam import actor as actor0
exec((root/"outputs/Close/movie.py").read_text().split("def actor")[1].split("win=vtk")[0].join(["def actor",""]).replace("SetFeatureAngle(43)","SetFeatureAngle(28)"))
cad.__globals__["actor"]=actor
bits=parts(1)
bits[7]=(tm.load('clean17.stl'),face)
for n,eye,focus,sc,w,h in [('V17', (0,-350,39.),(0,-17,39.),44.6,1240,1460), ('Rounded edge',(0,-370,17.5),(0,-17,17.5),19.,1690,922)]:
 scene=cad(bits,eye,focus,sc,w,h,True)
 import matplotlib.image as mpimg
 mpimg.imsave(out/(n+'.png'),scene)
