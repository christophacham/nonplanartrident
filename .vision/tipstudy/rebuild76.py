from pathlib import Path
import shutil
srcdir=Path('../../outputs/R2 250/76 One-piece nozzle cover/Source')
srcdir.mkdir(exist_ok=True)
shutil.copy('../../.working-cpap/32_0.brep',srcdir/'Original cover.brep')
lib=Path('nozzle74.py').read_text()
h=lib.split('def bridge')[0]+lib[lib.index('def camera()'):lib.index('def fasteners')]+lib[lib.index('def leadparts()'):lib.index(' # Dark grey sleeve')]
h+=''' yield 'Lead jacket',cyl([4.65,-24.32,20.00],X,.80,1.85).cut(cyl([4.6,-24.32,20],X,.69,.87)),'26343c'\n'''
a=Path('inner75.py').read_text();h+='import trimesh as tm\n'+a[a.index('target='):a.index('def cover()')].replace('prev.U=U;prev.D=D;prev.P=P','')
a=Path('solid76.py').read_text();h+=a[a.index('def base()'):a.index('def test(code)')]
a=Path('fix76.py').read_text();h+=a[a.index('def unit('):a.index('def fix()')]
h+="""
source=Path(__file__).resolve().parent
dest=source/'Generated'
dest.mkdir(exist_ok=True)
def make(code):
 g=design(code)
 org=cq.Shape.importBrep(str(source/'Original cover.brep'))
 r=org.fuse(g,tol=.000001).clean().cut(B([0,LIP-1.93,44],[100,4,110])).clean()
 assert r.isValid()and len(r.Solids())==1
 r.translate(tuple(datum)).exportStep(str(dest/(code+' cover.step')))
 m=mesh(r);m.update_faces(m.nondegenerate_faces(height=1e-7));m.update_faces(m.unique_faces());m.remove_unreferenced_vertices()
 assert m.is_volume and m.body_count==1
 m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,X));m.apply_translation(-m.bounds[0])
 m.export(dest/(code+' cover.stl'))
 print(code,m.volume,m.extents)
def camera_ref():
 a=cq.Assembly(name='76 EZON camera')
 l=P-.51*U
 for k,g,c in [('EZON '+k,mount(g),c)for k,g,c in camera()]+list(leadparts()):
  if k=='Flex core 4':
   g=curved([l+D*9.12,l+D*11.49,[0,-25.66,17.78],[.74,-25.4,19.60],[1.73,-24.91,19.95],[3.11,-24.7,19.98],[5.02,-24.7,19.98]],.131,.86)
  a.add(g.Solids()[0].translate(tuple(datum)),name=k,color=cq.Color(*[i/255 for i in bytes.fromhex(c)]))
 a.export(str(dest/'76 EZON camera.step'))
if __name__=='__main__':
 import sys
 make('C')
 camera_ref()
 if '--trials' in sys.argv:
  for k in 'AB':make(k)
"""
(srcdir/'build.py').write_text(h.replace('74 | DownDraft dual-purpose clamp','76 | DownDraft one-piece snap cover'))
(srcdir/'requirements.txt').write_text('cadquery==2.8.0\ntrimesh==5.2.5\nnumpy==2.5.5\nscipy==1.18.1\nnetworkx\n')
shutil.copytree(srcdir,'v76/check',dirs_exist_ok=True)
