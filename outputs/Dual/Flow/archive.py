from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import re
import numpy as np
from results import *
b=table('base',False);s=table('moderate',False)
assert len(s)==len(b)==12 and (b[:,1]==500).all() and (s[:,1]==400).all()
with ZipFile('V30 airflow study.zip','w',compression=ZIP_DEFLATED,compresslevel=5) as zip:
 for f in ['V30 airflow.png','Slots.csv','Read me.md','vol2.log','results.py','metrics.py','flow.py','report.py','verifyvoid.py','../twin.py']:zip.write(f,Path(f).name)
 for nm in ['base','moderate']:
  for dr in Path(nm).glob('??'):
   mesh=(dr/'meshcheck').read_text();assert 'Mesh OK' in mesh
   log=(dr/'log').read_text();assert log.strip().endswith('End')
   zip.writestr(str(dr/'check.txt'),mesh[mesh.index('Mesh stats'):])
   zip.writestr(str(dr/'residuals.txt'),log[log.index('Time = 1\n'):])
   zip.write(dr/'mesh.npz')
   for t in ([400,450,500] if nm=='base' else [300,350,400]):
    zip.write(dr/str(t)/'phi')
   zip.write(dr/('500' if nm=='base' else '400')/'U')
with ZipFile('V30 airflow study.zip') as z:assert z.testzip()==None
