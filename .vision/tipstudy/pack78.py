from release78 import *
import shutil,zipfile
dest=dst/'Source';dest.mkdir(exist_ok=True)
for file in ['32_1','32_2','32_3','32_4']:
 shutil.copy('../../.working-cpap/'+file+'.brep',dest/(file+'.brep'))
s=Path('fresh78.py').read_text().replace("dst=Path('../../outputs/R2 250/78 DownDraft M3')","dst=Path(__file__).resolve().parent/'Generated'").split("if __name__")[0]
a=Path('release78.py').read_text().split('def add(')[1]
s+='def add('+a.split('def top()')[0]+'''def top():
 return [cq.Shape.importBrep(str(Path(__file__).resolve().parent/('32_'+str(i)+'.brep'))).translate(tuple(datum)) for i in range(1,5)]
def assembly('''+a.split('def assembly(')[1].split("if __name__")[0]
s+='\n'+Path('fab78.py').read_text().split('from fresh78 import *')[1].split('def drawing():')[0]+'''if __name__=='__main__':
 work.mkdir(exist_ok=True)
 drawing();flat();assembly(build());prints()
'''
s=s.replace("work=Path('v78')","work=dst")
(dest/'build.py').write_text(s)
(dest/'requirements.txt').write_text('cadquery==2.8.0\nnumpy==2.5.5\ntrimesh==5.2.5\nscipy==1.18.1\nezdxf\n')
shutil.copy('../../outputs/R2 250/Full Onshape wiring/Voron LICENSE',dst/'Voron LICENSE')
if __name__=='__main__':
 a=assembly(cq.Shape.importBrep('v78/Cover.brep'))
 gs=cq.importers.importStep('../../outputs/R2 250/76 One-piece nozzle cover/76 EZON camera.step').solids().vals()
 for i,g in enumerate(gs):
  add(a,'76 EZON '+str(i+1),g,'0b6982' if not i else 'ffda61' if i in range(5,16,2) else '3b4549')
 path=dst/'78 Cover with EZON and hardware.step';a.export(str(path));stepcheck(path,46)
