from prev import *
k=sys.argv[1]
buildscene('side'+k)
if not target.exists():target.mkdir()
# paired before and after at the same scale
def export(g,src):
 scene=tm.Scene()
 for (tag,col),obj in g.items():
  if tag=='Frame' or tag=='Eco':continue
  m=obj.copy()
  m=m.apply_transform(tm.transformations.rotation_matrix(-np.pi/2,[1,0,0])@np.diag([.001,.001,.001,1]))
  m.visual=tm.visual.TextureVisuals(material=tm.visual.material.PBRMaterial(name=col,baseColorFactor=list(bytes.fromhex(col))+[255],metallicFactor=.05,roughnessFactor=.58,doubleSided=True))
  scene.add_geometry(m,node_name=tag+' '+col,geom_name=tag+' '+col)
 scene.export(src)
print(list(gr),flush=True)
allnew=['Toolhead','Sides','Bridge','SHT36','Loom']
before=['Toolhead','DD13','Splitter','Intakes','SHT36','Loom']
gr.update({kk:m for kk,m in scene.items() if kk[0] in before})
export({kk:m for kk,m in gr.items() if kk[0] in allnew},home/(k+'cad' if (home/(k+'cad')).exists() else '.')/'New assembly.glb')
for n,cam in [('Whole side',(2,-.47,.27)),('Front corner',(1.10,-1.65,.50)),('Side view',(2,0,0))]:
 for ver,tags in [('Before',before),('Proposed',allnew)]:
  view(k+ver+' '+n,cam,origin+[0,7,91],199,(1020,1280),tags,1)
