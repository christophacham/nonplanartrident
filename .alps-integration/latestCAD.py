from completeF import *
from clutch import drive_slide
from collect import fixed
from local import *
t=out/'77A R2 four endpoint corrections.step'
r=cq.Assembly.load(str(t),importType='STEP')
trims={b.name.split()[1]:b.obj.moved(r.loc*b.loc) for b in r.children}
def latest():
 n='70 ALPS - front lift system'
 a=cq.Assembly(name=n)
 rec,co=groupout()
 filtered=Group();filtered.cad=[v for v in rec.cad if "Floating hex" not in v[0]];filtered.attach(drive_slide());rec=filtered
 printstep(assemble("71 Receiver - sprung hex",rec),out/"71 Receiver - sprung hex.step")
 add(a,assemble('71 Receiver - motor and latches',rec),tool)
 add(a,assemble('71A CPAP - split cone F',co),tool)
 c=assemble('72 HC4 UHF Lite ALPS - cartridge',cartridges())
 for j,x in enumerate(tips):add(a,c,tool if j==2 else (x-195,64,-17.45),f'72 T{j} - HC4 UHF Lite ALPS')
 for k,(g,local) in fixed().items():
  if k.startswith('77 '):
   new=Group()
   for lab,col,b in g.cad:new.put(lab,col,trims.get(lab.split(' ')[0],b))
   g=new
   dump('latest77',Group(g))
   printstep(assemble(k,g),out/'77 R2 chassis harness - revised.step')
  add(a,assemble(k,g),local)
 p=out/'01 ALPS F - verified layout.step'
 printstep(a,p)
 q=cq.importers.importStep(str(p)).val()
 print('imported',len(q.Solids()),q.isValid(),bounds(q),flush=True)
if __name__=='__main__':latest()
