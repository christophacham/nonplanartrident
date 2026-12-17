from base import *
for i,g in enumerate(cq.importers.importStep("chariot.step").val().Solids()):
 dim(i,g); g.exportBrep(f'ch{i}.brep')
