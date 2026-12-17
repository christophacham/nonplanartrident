from pathlib import Path
import os,shutil
src=Path(os.environ['OUT'])/'Source'
orig=Path(os.environ['BASE'])/'.working-bed-wire'
r=Path(os.environ['R'])
for n in [6471,6472,6473,6474,6475,6476,6477,6479,6531,7319,7320,7323,7328,7330,7331,7438,7439,7440]:
 shutil.copyfile('r%d.brep'%n,src/('r%d.brep'%n))
shutil.copyfile(r/'Source/geometry.py',src/'geometry.py')
base=(orig/'base.py').read_text().split('def terminal')[0].replace("ROOT=Path(os.environ['R'])","ROOT=Path(__file__).resolve().parent").replace("out=ROOT/'Bed wiring'","out=ROOT.parent/'Rebuilt'").replace("sys.path.insert(0,str(ROOT/'Source'))","")
base+='\ndef export('+ (orig/'base.py').read_text().split('def export(')[1].split('def verify')[0]
(src/'base.py').write_text(base)
(src/'build.py').write_text((orig/'build.py').read_text().split("if __name__")[0].replace('def cad():\n return list(plateitems())+list(staticparts())',''))
(src/'saved.py').write_text((orig/'saved.py').read_text().split('def solids')[0])
(src/'flex.py').write_text((orig/'flex.py').read_text().split('def lead(')[0])
(src/'frame.py').write_text(Path('frame.py').read_text().split("if __name__")[0].replace("out=Path(os.environ['OUT'])","out=ROOT.parent/'Rebuilt'").replace("importBrep('r%d.brep'%i)","importBrep(str(ROOT/('r%d.brep'%i)))").replace("return cq.importers.importStep(str(ROOT/'20 R2 magnetic lift.step')).val().Solids()","return [cq.Shape.importBrep(str(ROOT/('plate%d.brep'%i))) for i in range(16)]"))
(src/'leads.py').write_text(Path('leads.py').read_text().split("if __name__")[0])
(src/'rebuild.py').write_text(Path('package.py').read_text().replace('from check import wrap,dist','').replace("if __name__=='__main__':","if __name__=='__main__':\n out.mkdir(exist_ok=True)"))
from frame import current
for i,o in enumerate(current()[:16]):o.exportBrep(str(src/('plate%d.brep'%i)))
