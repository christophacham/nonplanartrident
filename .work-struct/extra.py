from structure import *
g=formed(2);print(g.isValid(),g.Volume(),bounds(g),flush=True)
cq.exporters.export(g,str(results/'rearFinal.step'))
