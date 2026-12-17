from station import *
from references import refs
import csv
f=out/'Bench parts';f.mkdir(exist_ok=True)
with open(out/'Parts by station.csv','w') as file:
 w=csv.writer(file)
 w.writerow(['Station','Name','Item','Body','Function','Model count'])
 for i in range(4):
  a=cq.Assembly(name=codes[i]+' '+names[i]);groups=variant(i,0)
  for j,(role,n,g,c) in enumerate(groups+refs(i)):
   ref=j>=len(groups)
   w.writerow([codes[i],names[i],j+1,n,'fixture' if ref else role,int(not ref)])
   if ref:continue
   sh=g.translate(tuple(offset)).Solids()[0]
   a.add(sh,name=f'{j+1:02d} '+n,color=cq.Color(*[k/255 for k in bytes.fromhex(c)]))
  path=f/(codes[i]+' - '+names[i]+'.step')
  a.export(str(path),write_pcurves=True)
  chk=cq.importers.importStep(str(path)).val().Solids()
  print(path.name,len(chk),len(groups),flush=True)
  assert len(chk)==len(groups) and all(x.isValid() for x in chk)
