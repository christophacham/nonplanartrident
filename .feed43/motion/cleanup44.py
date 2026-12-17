import os,shutil
from pathlib import Path
p=Path(os.environ['R2'])/'Rear left flat bed'
fn=next(Path('corner/clean').glob('*.step'))
assert 'read back 205 True' in Path('corner/clean.log').read_text() and fn.stat().st_size>5000000
shutil.copy2(fn,p/fn.name)
a=p/'Read me.md';s=a.read_text().replace('The roller loops, gantry','The three service lines, gantry').replace('## XY and the actual sheet','[Open the inspection tab in Trident Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/92fa833e06d2f3b94727b632)\n\n## XY and the actual sheet')
s=s.replace('The CPAP is represented at its outer rib diameter and the small fan housing is simplified.','The CPAP is represented at its outer rib diameter. The inspection copy uses simplified fit shapes for the small fan housing, Bambu hotend and Nebula motor. The hotend tip and collet seat preserve their measured locations. The supplier originals were used for the local collision checks and renders. The two supplier parts raised translation faults in Onshape, so use the original Part Studio 31 for their fine details.')
a.write_text(s)
