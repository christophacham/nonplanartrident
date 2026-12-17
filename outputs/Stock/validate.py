from test import *
for f in ['NP250 - Stock T 260','Stock T - level','Stock T - 30 deg rear low']:
 g=cq.importers.importStep(f+'.step').val()
 print(f,g.isValid(),len(g.Solids()),bbox(g),round(g.Volume(),3),flush=True)
