from rings19 import *
f=dest/'00 DD19 - Installed hotends.step'
a=cq.importers.importStep(str(f)).val()
b=box(a)
print('reopen',len(a.Solids()),b)
assert abs(b[4]+.91205)<.02 and abs(b[0]+191.2898)<.001 and abs(b[1]-191.29)<.001
