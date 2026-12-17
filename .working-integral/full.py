from pathlib import Path
import sys,json
import vtk
import trimesh as tm,numpy as np
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
from PIL import Image
from prev import *
k=sys.argv[1];buildscene('side'+k)
gr.update({kk:m for kk,m in scene.items() if kk[0] in ['DD13','Splitter','Intakes']})
allnew=['Toolhead','Sides','Bridge','SHT36','Loom']
before=['Toolhead','DD13','Splitter','Intakes','SHT36','Loom']
def renderit():
 global gr
 app=tm.Scene()
 for (tag,col),obj in gr.items():
  if tag not in allnew:continue
  m=obj.copy().apply_transform(tm.transformations.rotation_matrix(-np.pi/2,[1,0,0])@np.diag([.001,.001,.001,1]))
  m.visual=tm.visual.TextureVisuals(material=tm.visual.material.PBRMaterial(name=col,baseColorFactor=list(bytes.fromhex(col))+[255],metallicFactor=.08,roughnessFactor=.58,doubleSided=True))
  app.add_geometry(m,node_name=tag+' '+col,geom_name=tag+' '+col)
 app.export(home/(k+'integrated.glb'))
 for n,cam in [('Across',(2,-.65,.3)),('Profile',(2,0,0)),('Angle',(1.08,-1.75,.35))]:
  for ver,tags in [('Old',before),('New',allnew)]:
   pic=k+ver+n
   view(pic,cam,origin+[1,8,89],207,(1120,1520),tags,2)
   # save the native full-resolution CAD render before the thumbnail
if __name__=='__main__':
 import prev
 prev.out=home/'HQ';prev.out.mkdir(exist_ok=True)
 # functions defined by exec in prev use prev.out
 renderit()
