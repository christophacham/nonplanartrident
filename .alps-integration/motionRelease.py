from pathlib import Path
import sys
s=Path('../.alps-lift/motion.py').read_text().replace('from display import *',"""from scene import *
from display import wires,air
import math
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
import render as rr
def h():return group([v for v in recv() if 'Swing latch' not in v[0]])
def supports():return group(loadmesh('rack','frame'))
def rack():return group(loadmesh('rack','moving'))
def lighttool():return group(active(),3200)
""").replace("src=Path('render.py')","src=Path('../.alps-lift/render.py')").replace("  for j in range(5):","""  # During the supported handoff the two jaws swing clear.
  ang=key(t,[[0,0],[3.86,0],[4.37,11.6],[6.94,11.6],[7.5,0],[16,0]])[0]
  for k,side in [('left',-1),('right',1)]:
   for jaw in a[k]:
    jaw.SetOrigin(side*19.35,19.7,0);jaw.SetPosition(*pos);jaw.SetOrientation(0,0,side*ang)
  for j in range(5):""").replace(" for j,x in enumerate(tips):",""" gg['left']=group([v for v in recv() if v[0]=='Swing latch L'])
 gg['right']=group([v for v in recv() if v[0]=='Swing latch R'])
 for j,x in enumerate(tips):""")
s=s.replace('198,0,169','198,0,153.251').replace('HC4  /  ALPS','ALPS   /   F').replace("out/'Front lift and nozzle probe.mp4'","out/'ALPS F - transfer and probe.mp4'").replace('Concept motion  /  Illustrative timing','Concept motion  /  Hose shortened')
Path('motionF.py').write_text(s)
