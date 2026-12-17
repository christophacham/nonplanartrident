import cadquery as cq
from pathlib import Path
s=cq.importers.importStep(str(next(Path('kit').glob('*.step')))).val()
a=s.Solids()
print('reopened',len(a),[i for i,x in enumerate(a) if not x.isValid()],flush=True)
