from test import *
for f in ['NP250 - Captured pivots','Captured bed - level','Captured bed - 30 deg rear low']:
 g=cq.importers.importStep(f+'.step').val()
 print(f,g.isValid(),len(g.Solids()),bbox(g),round(g.Volume(),3),flush=True)
