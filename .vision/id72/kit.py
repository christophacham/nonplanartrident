"""Rebuild the four mounted arms and the two assemblies used by Onshape."""
from fixtures import *
def combine(folder):
 for group,title in [('CEF','72 IMX415 CEF'),('G','G - right upright mockup')]:
  kit=cq.Assembly(name='72 IMX415 CEF' if group=='CEF' else '72G IMX415 - right cooler')
  total=0
  for k in group:
   g=cq.Shape.importBrep(str(folder/(k+'.brep')))
   for n,f,c in items(k,g):
    add(kit,k+' '+n,f,c);total+=f.Volume()
  filename=str(folder/(title+'.step'))
  kit.export(filename)
  geo=cq.importers.importStep(filename).solids().vals()
  print(title, len(geo),len(group)*36, sum(j.Volume()for j in geo)-total,flush=True)
  assert len(geo)==len(group)*36
  for j,part in enumerate(geo):assert part.isValid(),(j,part.Volume())
  print('Valid parts',len(geo),flush=True)
if __name__=='__main__':combine(Path(sys.argv[1]))
