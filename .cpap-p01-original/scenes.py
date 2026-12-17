from examine import *
from route import paths
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
import meshoptimizer as mo
from collections import defaultdict
from trimesh.visual.material import PBRMaterial
exec((old/'hw/graphics3.py').read_text().split('def mesh(m,num):')[1].split('def export(name')[0].strip('\\n').replace(' v=m.copy()', 'def small(m,num):\n v=m.copy()',1))
groups=defaultdict(list)
def register(tag,clr,m,n=None):
 if n and len(m.faces)>n:m=small(m,n)
 groups[tag,clr].append(m)
def generate():
 for k,m in base().items():
  col='343e4b'
  if k.startswith('duct'):col='333842'
  elif k in ['H56','H35','H26','H34']:col='424c59'
  elif k in ['C0','H50','H44','H46']:col='da2028'
  elif k in ['H0','H1','H54','Nebula']:col='222833'
  elif k in ['H4','H55']:col='a28060' if k=='H55' else '383e46'
  elif k in ['H16','H17','H18','C2','C4']:col='c99556'
  else:col='7d8791'
  if k in ['H57','H58','H59','H53']:continue
  register('DD13' if k.startswith('duct') else 'Toolhead',col,m.copy().apply_translation(origin),22000 if k in ['H55','H56','C0','Nebula','H4','H26'] or k.startswith('duct') else 1600)
 for tag in ['35','36','37','42']:
  for key,(s,col,loc) in getParts(tag).items():
   m=mesh(s)
   if loc:m.apply_translation(origin)
   if col==dark:col='465361'
   if key.startswith('Eco Turbo'):col='505b68'
   register({'35':'Intakes','36':'SHT36','37':'Splitter','42':'Loom'}[tag],col,m,18000)
 for tag in [10,20,40,41,50]:
  for i,n,col,b,m in hw(tag):
   if tag==10 and ('16 R2 spool' in n or 'panel' in n.lower() or i in (576,577,578,579,584,585,586,587,588,617)): continue
   if tag!=41 and max(b[3:]-b[:3])<16:continue
   color='3c4652' if col not in ['a0a0a0','cbcbcb','63666a'] else '73808d'
   if tag==10 and col=='f00000':color='bc202a'
   if tag==41 and i>=19 and i!=20:continue
   if tag==41:color='db222b' if i in (15,16,20) else '343b47'
   if tag==20:color='717b86' if i in (0,5) else '394752'
   register('Eco' if tag==41 else 'Frame',color,m,3300 if tag==41 else (2400 if max(b[3:]-b[:3])>150 else 900))
 # Low relief ribs indicate the flexible section. The checked STEP is its 19 mm smooth envelope.
 hh,cc=paths()
 for e in hh:
  for l in np.arange(2.6,e.Length()-1.1,4.6):
   a=e.positionAt(l/e.Length());v=e.tangentAt(l/e.Length())
   t=tm.creation.torus(9.35,.31,major_sections=28,minor_sections=6)
   t.apply_transform(tm.geometry.align_vectors([0,0,1],v.toTuple()));t.apply_translation(a.toTuple());register('Loom','65717e',t)
 s=tm.Scene()
 prepared={}
 for (tag,col),ms in groups.items():
  m=normals(tm.util.concatenate(ms));prepared[tag,col]=m
  m=m.copy().apply_transform(tm.transformations.rotation_matrix(-np.pi/2,[1,0,0])@np.diag([.001,.001,.001,1]))
  m.visual=tm.visual.TextureVisuals(material=PBRMaterial(name=col,baseColorFactor=list(bytes.fromhex(col))+[255],metallicFactor=.38 if col in ['7d8791','b1b9c3','c99556'] else .08,roughnessFactor=.55,doubleSided=True))
  s.add_geometry(m,node_name=tag+' '+col,geom_name=tag+' '+col)
 pickle.dump(prepared,open('scenes.pkl','wb'))
 f=out/'DownDraft CPAP - layout.glb'
 s.export(f);print(len(s.geometry),len(tm.load_scene(f).geometry))
if __name__=='__main__':generate()
