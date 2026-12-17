from d17 import *
exec((root/'outputs/Level/plots.py').read_text().split('from twin import *')[1].split('if __name__')[0].replace('../Close/movie.py',str(root/'outputs/Close/movie.py')))
def regs(j):return cq.Shape.importBrep(f'v15hw{j}.brep')
from trimesh.visual.material import PBRMaterial
def showcol(i):
 if i in (0,1,3,7):return '#252c37'
 if i in (2,6):return '#8fa2b3'
 if i in (4,55):return '#455973' if i==4 else '#967c52'
 if i in (16,17,18):return '#dbac58'
 if i in (26,53):return '#727899'
 if i in (34,35):return ['#417290','#c8a04d'][i-34]
 if i in (44,50):return '#af4631'
 if i in (9,10):return '#568486'
 if i==54:return '#30343d'
 if i==57:return '#ae497c'
 return '#98a5b3'
bodies=[(tm.load('clean17.stl'),'#dc683e','DD17 rounded cover'),(mk(36),'#404955','Left 4010'),(mk(37),'#404955','Right 4010')]
names={2:'Right M3x40',6:'Left M3x40',26:'Carriage',56:'PCB bracket',54:'Silicone sock',55:'Hotend',0:'Impeller',1:'Intake fan',3:'Right blower',7:'Left blower'}
for i in range(60):
 path=Path(f'g{i}.stl')
 if not path.exists():regs(i).exportStl(str(path),tolerance=.014,angularTolerance=.16,relative=False)
 m=mesh(cq.Shape.importBrep("upper%d.brep"%(0 if i==5 else 3))) if i in (5,8) else tm.load(path)
 if m.volume<0:m.invert()
 bodies.append((m,showcol(i),names.get(i,'Hardware %02d'%i)))
bodies.append((tm.load('Nebula.stl'),'#5a9093','Nebula motor - V4 reference'))
for t in [1,2,4,5]:
 b=cq.Shape.importBrep(f"upper{t}.brep");bodies.append((mesh(b),"#9cadbd" if t%3==1 else "#d9a03d",("Left" if t<3 else "Right")+(" top M3x6" if t%3==1 else " cover insert")))
scene=tm.Scene()
for m,col,name in bodies:
 p=m.copy()
 p.visual=tm.visual.TextureVisuals(material=PBRMaterial(baseColorFactor=[int(col[k:k+2],16) for k in (1,3,5)]+[255],metallicFactor=.07,roughnessFactor=.69,doubleSided=True))
 p.apply_transform(tm.transformations.rotation_matrix(-np.pi/2,[1,0,0]));p.apply_scale(.001)
 scene.add_geometry(p,geom_name=name,node_name=name)
scene.export(out/'DD17 - assembled toolhead.glb')
for name,b,eye,focus,sc,w,h in [('Front',bodies,(0,-320,71),(0,-8,77),87,860,1470),('Inspect',bodies,(40,-245,-56),(0,-17,29),22,1600,900),('Rear',bodies[:1],(80,210,-26),(0,-20,30),21,1600,900)]:
 image=render([(m,c) for m,c,n in b],eye,focus,sc,w,h,bg='#f3f6f9')
 image.save(name+'17.png')
 image.thumbnail((525,530));image.save(name+'17s.png')
