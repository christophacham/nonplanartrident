from collect import *
from receiver import head,ducts
import re
def add(a,group,p,nm=None):
 a.add(group,loc=cq.Location(cq.Vector(*p)),name=nm if nm else group.name)
def groupout():
 h=head('I')
 g=merged(h)
 dump('head',Group(g))
 rec=Group();rec.attach(h['Seat']);rec.attach(h['Drive']);rec.attach(h['Jaws'])
 cooler=Group();cooler.attach(h['Manifold']);cooler.attach(h['Outlets'])
 return rec,cooler
def printstep(a,p):
 a.export(str(p),write_pcurves=False)
 print('written',p,p.stat().st_size,flush=True)
def create():
 name='70 ALPS - front lift and toolchanger'
 a=cq.Assembly(name=name)
 rec,co=groupout()
 m=assemble('71 Receiver - motor and latches',rec)
 d=assemble('71A CPAP - split cone I',co)
 printstep(m,out/(m.name+'.step'));printstep(d,out/(d.name+'.step'))
 add(a,m,tool);add(a,d,tool)
 c=assemble('72 ALPS cartridge',cartridges())
 for j,x in enumerate(tips):
  add(a,c,tool if j==2 else (x-195,64,-17.45),f'72 T{j} - HC4 UHF Lite ALPS')
 print('active on T2',flush=True)
 for k,(g,local) in fixed().items():add(a,assemble(k,g),local)
 p=out/(name+'.step')
 printstep(a,p)
 q=cq.importers.importStep(str(p)).val();print('imported',len(q.Solids()),q.isValid(),bounds(q),flush=True)
if __name__=='__main__':create()
