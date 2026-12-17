from cartridge import *
from checkcad import check
def export(p,title):
 assembly=cq.Assembly(name=title)
 for block,group in p.items():
  g=cq.Assembly(name=block)
  for i,(n,c,b) in enumerate(group.cad):
   if not b.isValid():print('FAILED',block,i,n,flush=True)
   g.add(b,name=f'{i+1:02d} {n}',color=cq.Color(*[x/255 for x in bytes.fromhex(c)]))
  assembly.add(g)
 path=folder/(title+'.step');assembly.export(str(path))
 print('STEP complete',path,flush=True)
 q=cq.importers.importStep(str(path)).val()
 print('VALID',q.isValid(),len(q.Solids()),flush=True)
if __name__=='__main__':
 p=parts2()
 print('built',[(n,len(g)) for n,g in p.items()],flush=True)
 m={k:Group(g) for k,g in p.items()}
 for name,val in [('groups',m),('alps',merged(m))]:
  pickle.dump(val,open(cwd/(name+'.tmp'),'wb'));(cwd/(name+'.tmp')).replace(cwd/(name+'.pkl'))
 if 'skip' not in sys.argv:export(p,'C2 - HC4 ALPS cartridge')
 check(p)
