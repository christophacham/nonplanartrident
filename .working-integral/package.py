from pathlib import Path
import sys,shutil,zipfile,json,csv
out=Path('../outputs/R2 250/Integrated CPAP').resolve()
src=out/'CAD source';src.mkdir(exist_ok=True)
st=out/'Print STLs';st.mkdir(exist_ok=True)
cp=Path('../.working-cpap')
for name,dst in [('SideR','01 H2S - Left and right sides'),('Bridge1','02 H2S - Inlet halves')]:
 shutil.copy(f'release/{name}.3mf',out/(dst+'.3mf'))
 for path in Path('slice'+name).glob('*.stl'):shutil.copy(path,st/path.name)
for i,n in [('Rintegrated.glb','DownDraft V9.glb'),('ClearanceToolhead - red cuff band.csv','Travel check.csv'),('sidesR.png','Internal air path.png'),('HQ/RNewAcross.png','Side.png'),('HQ/RNewAngle.png','Front corner.png'),('HQ/RNewProfile.png','Profile.png')]:shutil.copy(i,out/n)
for f in ['parts.py','setup.py']:
 s=(cp/f).read_text().split("if __name__")[0].split('def hw(')[0].replace("out=root/'outputs/R2 250/CPAP prototype'","out=Path.cwd()")
 (src/f).write_text(s)
(src/'info.py').write_text('from parts import *\nhome=Path.cwd()\n')
def stand(name,s):
 (src/(name+'.py')).write_text(s.replace('from contact import test,cmake','').replace('from contact import *','from info import *').replace('from body import *','from body2 import *').replace('from shell import *','from body2 import *'))
for n in ['skin','body2','refine','detail','crown','mounts']:
 s=Path(n+'.py').read_text().split('if __name__')[0]
 if n=='skin':s=s.split('def upper(')[0]+ 'def arcpart():'+s.split('def arcpart():')[1].split('def capAir')[0]
 if n=='refine':s=s.split('def duct(k)')[0]
 stand(n,s)
s=Path('split.py').read_text().split('for k in sys.argv')[0]
stand('seam',s)
(src/'make.py').write_text('''from crown import bridge
from seam import cut
from detail import *
def generate():
 save(upper9(),'passupper9')
 q=bridge()
 save(q,'crown')
 cut('C1',.233,7.25,0)
 # Set the bore position and slot geometry in refine.py under R.
 g=deco(finish(build('R'))).cut(box((-52,14.5948,1),(52,16,122)),tol=.000001).clean()
 bodies=[('Left side',g.mirror('YZ')),('Right side',g),('Inlet front',read('C10')),('Inlet rear',read('C11'))]
 a=cq.Assembly(name='Integrated CPAP')
 for n,item in bodies:
  assert item.isValid() and len(item.Solids())==1
  a.add(item.Solids()[0].translate(tuple(origin)),name=n,color=cq.Color(.16,.18,.21))
 a.export('Rebuilt four parts.step',write_pcurves=False)
 s=cq.importers.importStep('Rebuilt four parts.step').val().Solids()
 print('Reloaded',len(s),'solids')
 assert len(s)==4 and all(k.isValid() for k in s)
if __name__=='__main__':generate()
''')
for name in ['C10','C11','sideR']:shutil.copy(name+'.brep',src/(name+'.brep'))
for n in ['gcheck.log','fitR.log','motionR.log','finalair.log','qa.log','left.log','countR.log','ca.log']:
 shutil.copy(n,src/n)
case=out/'OpenFOAM';case.mkdir(exist_ok=True)
for n in ['BR','BS','BW']:
 folder=case/n
 folder.mkdir(exist_ok=True)
 for f in ['check.log','flow.log','continued.log','mesh.npz','index.npz']:
  shutil.copy(Path('cfd')/n/f,folder/f)
 if n=='BR':
  for f in ['0','system','constant','210']:shutil.copytree(Path('cfd')/n/f,folder/f,dirs_exist_ok=True)
for f in ['summary.py','analysis.py','real.py','geom.py','BB.npz','skinR.stl','R.stl','upper9.stl','solve.sh','BR.log']:
 shutil.copy(Path('cfd')/f,case/f)
for filename in ('Left - CPAP side.stl','Right - CPAP side.stl','Inlet - front.stl','Inlet - back.stl'): assert (st/filename).is_file()
print('prepared')
