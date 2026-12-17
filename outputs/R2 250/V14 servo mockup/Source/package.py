from route import *
def save():
 a=cq.Assembly(name='V14 study - front left dock and wiring')
 q=complete()
 for j,(label,g,col) in enumerate(q):
  assert g.isValid() and len(g.Solids())==1,(j,label)
  a.add(g.Solids()[0],name=f'{j+1:02} '+label,color=cq.Color(*[x/255 for x in bytes.fromhex(col)]))
 f=dest/'V14 cartridge and cable.step'
 a.export(str(f),write_pcurves=True)
 b=cq.importers.importStep(str(f)).val().Solids()
 print('STEP',len(b),f.stat().st_size,flush=True)
 assert len(b)==len(q) and all(s.isValid() for s in b)
 test(q)
if __name__=='__main__':save()
