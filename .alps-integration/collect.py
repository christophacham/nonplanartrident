from local import *
import rack,service,harness60,cartridge
from functools import lru_cache
def cleanname(n):
 return n.replace('/','-').replace(':','-').replace('×','x').replace('°','deg').replace('Ø','D').strip()
def assemble(n,g):
 ass=cq.Assembly(name=n)
 for i,(key,c,s) in enumerate(g.cad):
  if not s.isValid():raise ValueError(key)
  ass.add(s,name=f'{i+1:02d} '+cleanname(key),color=cq.Color(*[v/255. for v in bytes.fromhex(c)]))
 return ass
def export(a,n):
 p=out/(n+'.step')
 a.export(str(p),write_pcurves=False)
 print(n,p.stat().st_size,flush=True)
 return p
def cartridges():
 d=cartridge.parts2()
 save=Group()
 for g in d.values():save.attach(g)
 return save
def fixed():
 return {'73 Frame - lift drive and comb':(rack.frame(),rack.BASE),'74 Moving beam - five stations':(rack.moving(),(-195.,64.,-17.45)),'75 PTFE and tool looms':(rack.lines(True,153.251),rack.BASE),'76 CPAP supply and carriage loom':(service.service(),(0,0,0)),'77 R2 chassis harness':(harness60.harness60(),(0,0,0))}
if __name__=='__main__':
 a=cartridges();print('cartridge',len(a.cad),flush=True)
 c=assemble('72 HeatCore 4 ALPS cartridge',a)
 export(c,'72 HeatCore 4 ALPS cartridge')
 dp=fixed()
 for key,(group,p) in dp.items():
  print(key,len(group.cad),p,bounds(group.cad[-1][2]),flush=True)
  asm=assemble(key,group)
  export(asm,key)
