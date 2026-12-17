from revise import *
r=c.importers.importStep(str(out/'R2 curved front - five parts.step'))
print(len(r.vals()))
for o in r.vals():
 print(o.isValid(),len(o.Solids()))
 for q in o.Solids():show('final',q)
