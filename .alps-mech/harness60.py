"""Static Trident 60 harness. The service tail and flexible tool leads belong to the rack model."""
from pathlib import Path
from functools import lru_cache
import csv,sys,pickle
import cadquery as cq
wd=Path(__file__).resolve().parent
sys.path.insert(1,str(wd.parent/'.alps-lift'))
from geom import Group
src=wd.parent/'outputs/R2 250/Chainless wiring'
dst=wd.parent/'outputs/R2 250/ALPS mechanics'
original=src/'60 Chainless wiring.step'
RETIRED={'M03','S01','S10','S11','S12','TM19','TM20'}|{f'H0{i}' for i in range(1,8)}
@lru_cache(None)
def harness60():
 a=cq.Assembly.load(str(original),importType='STEP')
 g=Group();gone=set()
 for part in a.children:
  idx=part.name.split(' ')[0]
  if idx in RETIRED:
   gone.add(idx)
   continue
  n=part.name
  c=''.join('%02X'%round(q*255) for q in part.color.toTuple()[:3])
  obj=part.obj.moved(a.loc*part.loc)
  if not obj.isValid(): raise ValueError(n)
  g.put(n,c,obj)
 assert gone==RETIRED and len(g.cad)==119
 return g
def update():
 g=harness60()
 print(len(g),len(g.cad),flush=True)
 pickle.dump(Group(g),open(wd/'harness60.pkl','wb'))
 cuts=[];mapid={}
 for title in ('Route schedule','Tie positions'):
  with open(src/(title+'.csv'),encoding='utf-8-sig') as f:
   r=csv.reader(f);head=next(r);rows=list(r)
  with open(dst/('60 - '+title+'.csv'),'w',encoding='utf-8-sig') as f:
   w=csv.writer(f);w.writerow(head)
   for row in rows:
    k=row[0]
    if k in {'REFS37','REFS42'}:continue
    if k in RETIRED:
     cuts.append([k,row[1],('Retired head restraint' if k.startswith('TM') else 'Replaced by cassette and drive' if k.startswith('H') else 'Cutter and servo retired')])
     continue
    mapid[k]=row[1] if title=='Route schedule' else 'Restraints'
    w.writerow(row)
 with open(dst/'60 - Removed references.csv','w') as f:
  w=csv.writer(f);w.writerow(['ID','Former group','Reason']);w.writerows(cuts)
 assert len(cuts)==14
 sets={};master=cq.Assembly(name='60R2 ALPS fixed wiring')
 for n,c,b in g.cad:
  key=n.split(' ')[0]
  k=mapid.get(key,'PE identification')
  if k not in sets:sets[k]=cq.Assembly(name=k)
  sets[k].add(b,name=n,color=cq.Color(*[i/255 for i in bytes.fromhex(c)]))
 for a in sets.values():master.add(a)
 path=dst/'60R2 - Chainless wiring.step'
 master.export(str(path),write_pcurves=False)
 print(path.name,len(sets),flush=True)
 t=cq.importers.importStep(str(path)).val()
 assert t.isValid() and len(t.Solids())==119
 print('STEP verified',len(t.Solids()),flush=True)
if __name__=='__main__':update()
