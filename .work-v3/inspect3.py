from check3 import *
r=json.loads((out/'Placement.json').read_text())[0]
b=cq.importers.importStep(str(next(out.glob('29U*step')))).val()
for i,g in enumerate(b.Solids()):
 if not g.isValid():print('bad',r[i][2],i, bounds(g),[f.geomType() for f in g.Faces() if not f.isValid()],flush=True)
