import numpy as np,trimesh as tr
from inspectbase import *
from pathlib import Path
out=Path('../../outputs/R2 250/Front skirt proposal')
sc=tr.Scene()
def part(name,src,rgb=(44,48,53),r=.48,metal=.02):
 if isinstance(src,str):
  f=Path(src+'.stl')
  if not f.is_file(): f=Path('../ideas')/f
  m=tr.load(f)
 else:m=src.copy()
 m.apply_transform(np.array([[.001,0,0,0],[0,0,.001,.551],[0,-.001,0,0],[0,0,0,1]]))
 m.visual=tr.visual.TextureVisuals(material=tr.visual.material.PBRMaterial(name=name,baseColorFactor=[*rgb,255],roughnessFactor=r,metallicFactor=metal,doubleSided=True))
 sc.add_geometry(m,geom_name=name,node_name=name)
red=(225,12,17)
for n,src in [('Curved honeycomb','sweep'),('Display surround','newbody'),('Left front corner','foot14'),('Right front corner','foot9')]:
 part(n,src)
for n,src in [('Bezel accent','newred'),('Left foot pad','base15'),('Right foot pad','base10')]:
 part(n,src,red)
for n,src in [('Left rubber foot','base13'),('Right rubber foot','base8'),('Cable liner','closed')]:
 part(n,src,(20,21,23),.64)
part('LCD','lcd',(28,43,54),.22)
part('Glass','glass',(13,17,22),.19)
part('Frame rail','base16',(32,36,40),.38,.55)
for n,src in [('Left skirt','end2'),('Right skirt','end3')]:
 m=tr.load(src+'.stl')
 m=m.slice_plane([0,118,0],[0,-1,0])
 part(n+' section',m)
for n,src in [('Tray','tcable tray'),('Plug saddle','tsaddle'),('Cable rest','tlead bridge')]:
 part(n+' reference',src,(61,65,69))
for i in range(4):
 part(f'USB {i+1} 5 mm jacket','../w'+str(i),(80,84,88),.74)
 part(f'USB {i+1} plug','plug'+str(3*i+1),(37,37,39))
dest=out/'Front skirt - design study.glb'
sc.export(str(dest),include_normals=False)
check=tr.load_scene(dest)
print('GLB',len(check.geometry),check.bounds)
assert len(check.geometry)==len(sc.geometry)
