from cfg import *
g=cq.importers.importStep(str(out/'00 DD18 - Four hotends.step')).val()
print(len(g.Solids()),len(g.Shells()),box(g),flush=True)
for a in g.Compounds()[:10]:print(len(a.Solids()),box(a).round(2),flush=True)
