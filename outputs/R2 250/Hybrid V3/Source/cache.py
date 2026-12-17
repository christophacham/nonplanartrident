from library import *
import csv
s=cq.Compound.makeCompound(cq.importers.importStep(str(root/'Hybrid Main/CAD/V37 Hybrid V2 installed.step')).vals()).Solids()
old={int(r[1])-1:r[0] for r in list(csv.reader((root/'Hybrid Main/CAD/V37 placement check.csv').open()))[1:]}
Path('cache').mkdir(exist_ok=True)
for i,g in enumerate(s):
  g=g.translate((0,0,-65));g.exportBrep('cache/'+str(i)+'.brep')
  print(i,old.get(i,'retained'),*bounds(g).ravel().round(2))
